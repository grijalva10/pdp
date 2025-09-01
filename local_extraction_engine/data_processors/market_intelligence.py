#!/usr/bin/env python3
"""
Market Intelligence Data Processor

Processes raw CoStar extraction data to create advanced marketing intelligence
for landlord and tenant targeting campaigns.

Key Features:
- Company portfolio analysis and scoring
- Contact role classification and prioritization  
- Market timing and opportunity identification
- Financial performance benchmarking
- Relationship mapping and network analysis
- Lead qualification and scoring

Business Intelligence Outputs:
- Landlord targeting profiles (portfolio size, performance, contact info)
- Tenant targeting profiles (lease expirations, expansion patterns, decision makers)
- Investment fund tracking (acquisition strategies, portfolio companies)
- Market opportunity analysis (underperforming assets, timing opportunities)
- Contact intelligence (decision maker identification, communication preferences)
"""

import logging
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Set, Tuple
from collections import defaultdict
import hashlib
import re
from pathlib import Path

class MarketIntelligenceProcessor:
    """
    Advanced processor for creating marketing intelligence from CoStar data
    
    Transforms raw extraction data into actionable business intelligence
    for commercial real estate marketing campaigns.
    """
    
    def __init__(self, config: Dict = None):
        """
        Initialize market intelligence processor
        
        Args:
            config: Processing configuration options
        """
        self.config = config or self._get_default_config()
        self.logger = logging.getLogger(__name__)
        
        # Intelligence metrics
        self.intelligence_data = {
            "landlord_profiles": {},
            "tenant_profiles": {},  
            "investment_funds": {},
            "market_opportunities": {},
            "contact_intelligence": {},
            "portfolio_analysis": {},
            "timing_opportunities": {}
        }
        
        # Processing statistics
        self.stats = {
            "companies_analyzed": 0,
            "contacts_classified": 0,
            "opportunities_identified": 0,
            "portfolios_analyzed": 0,
            "processing_errors": []
        }
    
    def _get_default_config(self) -> Dict:
        """Default configuration for market intelligence processing"""
        return {
            "scoring": {
                "landlord_portfolio_weight": 0.3,
                "financial_performance_weight": 0.2, 
                "contact_quality_weight": 0.2,
                "market_activity_weight": 0.3
            },
            "thresholds": {
                "large_portfolio_min_properties": 5,
                "institutional_investor_min_properties": 10,
                "high_value_tenant_min_sf": 50000,
                "lease_expiration_window_months": 24
            },
            "classification": {
                "landlord_types": ["institutional", "reit", "private_equity", "family_office", "individual"],
                "tenant_types": ["anchor", "credit", "growing", "downsizing", "relocating"],
                "contact_roles": ["decision_maker", "influencer", "gatekeeper", "user"]
            }
        }
    
    def process_comprehensive_data(self, extraction_results: Dict) -> Dict[str, Any]:
        """
        Main processing method - transform extraction data into intelligence
        
        Args:
            extraction_results: Results from ComprehensiveExtractionWorkflow
            
        Returns:
            Processed marketing intelligence data
        """
        try:
            self.logger.info("=== Processing Market Intelligence ===")
            
            processed_data = extraction_results.get("processed_data", {})
            
            # Extract base data
            companies = processed_data.get("companies", {})
            contacts = processed_data.get("contacts", {})
            properties = processed_data.get("properties", {})
            lease_deals = processed_data.get("lease_deals", {})
            relationships = processed_data.get("relationships", [])
            
            # Process intelligence layers
            self._analyze_landlord_profiles(companies, properties, relationships)
            self._analyze_tenant_profiles(companies, lease_deals)
            self._identify_investment_funds(companies, relationships)
            self._classify_contact_intelligence(contacts, companies)
            self._identify_market_opportunities(companies, properties, lease_deals)
            self._analyze_timing_opportunities(lease_deals)
            self._calculate_portfolio_metrics(companies, relationships, properties)
            
            self.logger.info("=== Market Intelligence Processing Complete ===")
            
            return {
                "intelligence_data": self.intelligence_data,
                "processing_stats": self.stats,
                "configuration": self.config,
                "processing_timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            self.logger.error(f"Market intelligence processing failed: {str(e)}")
            self.stats["processing_errors"].append({
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "context": "main_processing"
            })
            raise
    
    def _analyze_landlord_profiles(self, companies: Dict, properties: Dict, relationships: List):
        """Analyze and score landlord companies for targeting"""
        self.logger.info("Analyzing landlord profiles...")
        
        landlord_profiles = {}
        
        # Group properties by landlord
        landlord_properties = defaultdict(list)
        for relationship in relationships:
            if relationship.get("relationship_type") == "landlord_property":
                company_id = relationship["company_id"]
                property_id = relationship["property_id"]
                landlord_properties[company_id].append(property_id)
        
        # Analyze each landlord
        for company_id, property_ids in landlord_properties.items():
            company = companies.get(company_id, {})
            
            profile = {
                "company_id": company_id,
                "company_name": company.get("name", "Unknown"),
                "property_count": len(property_ids),
                "property_ids": property_ids,
                "landlord_type": self._classify_landlord_type(company, len(property_ids)),
                "portfolio_metrics": self._calculate_landlord_portfolio_metrics(property_ids, properties),
                "contact_info": self._extract_company_contacts(company_id, companies),
                "investment_activity": self._analyze_investment_activity(company),
                "opportunity_score": 0,  # Will be calculated
                "targeting_priority": "medium",  # Will be classified
                "analysis_timestamp": datetime.now().isoformat()
            }
            
            # Calculate opportunity score
            profile["opportunity_score"] = self._calculate_landlord_opportunity_score(profile)
            profile["targeting_priority"] = self._classify_targeting_priority(profile["opportunity_score"])
            
            landlord_profiles[company_id] = profile
        
        self.intelligence_data["landlord_profiles"] = landlord_profiles
        self.stats["companies_analyzed"] += len(landlord_profiles)
        self.logger.info(f"Analyzed {len(landlord_profiles)} landlord profiles")
    
    def _classify_landlord_type(self, company: Dict, property_count: int) -> str:
        """Classify landlord by type and scale"""
        company_name = company.get("name", "").lower()
        
        # Institutional indicators
        institutional_keywords = ["reit", "fund", "capital", "investment", "properties", "real estate", "llc", "lp"]
        if any(keyword in company_name for keyword in institutional_keywords):
            if property_count >= self.config["thresholds"]["institutional_investor_min_properties"]:
                return "institutional"
            else:
                return "private_equity"
        
        # Portfolio size classification
        if property_count >= self.config["thresholds"]["large_portfolio_min_properties"]:
            return "portfolio_owner"
        else:
            return "individual_owner"
    
    def _calculate_landlord_portfolio_metrics(self, property_ids: List, properties: Dict) -> Dict:
        """Calculate portfolio performance metrics"""
        metrics = {
            "total_properties": len(property_ids),
            "property_types": defaultdict(int),
            "average_building_size": 0,
            "total_building_area": 0,
            "geographic_concentration": "unknown",
            "performance_indicators": {}
        }
        
        total_area = 0
        area_count = 0
        
        for property_id in property_ids:
            property_data = properties.get(property_id, {})
            building_info = property_data.get("building_info", {})
            
            # Property type distribution
            property_type = property_data.get("property_type_id", "unknown")
            metrics["property_types"][str(property_type)] += 1
            
            # Building size analysis
            building_area = building_info.get("buildingArea")
            if building_area:
                try:
                    # Handle formatted strings like "22,419 SF"
                    if isinstance(building_area, str):
                        # Remove commas, "SF", and other text, keep only numbers
                        clean_area = ''.join(c for c in building_area if c.isdigit() or c == '.')
                        area_value = float(clean_area) if clean_area else 0
                    else:
                        area_value = float(building_area)
                    
                    if area_value > 0:
                        total_area += area_value
                        area_count += 1
                except (ValueError, TypeError):
                    self.logger.warning(f"Invalid building area value: {building_area}")
        
        if area_count > 0:
            metrics["average_building_size"] = total_area / area_count
            metrics["total_building_area"] = total_area
        
        return dict(metrics)
    
    def _calculate_landlord_opportunity_score(self, profile: Dict) -> float:
        """Calculate landlord targeting opportunity score"""
        score = 0.0
        weights = self.config["scoring"]
        
        # Ensure all weights are numeric
        for key, value in weights.items():
            if isinstance(value, str):
                try:
                    weights[key] = float(value)
                except ValueError:
                    self.logger.warning(f"Invalid weight value for {key}: {value}, using 0.0")
                    weights[key] = 0.0
        
        # Portfolio size score
        property_count = profile["property_count"]
        if property_count >= 10:
            portfolio_score = 10
        elif property_count >= 5:
            portfolio_score = 7
        elif property_count >= 2:
            portfolio_score = 5
        else:
            portfolio_score = 3
        
        score += portfolio_score * weights["landlord_portfolio_weight"]
        
        # Landlord type score
        type_scores = {
            "institutional": 10,
            "reit": 9,
            "private_equity": 8,
            "portfolio_owner": 6,
            "individual_owner": 4
        }
        type_score = type_scores.get(profile["landlord_type"], 3)
        score += type_score * weights["financial_performance_weight"]
        
        # Contact availability score
        contact_score = 5 if profile["contact_info"] else 2
        score += contact_score * weights["contact_quality_weight"]
        
        # Default market activity score (would need more data for full calculation)
        score += 5 * weights["market_activity_weight"]
        
        return round(score, 2)
    
    def _analyze_tenant_profiles(self, companies: Dict, lease_deals: Dict):
        """Analyze tenant companies for targeting opportunities"""
        self.logger.info("Analyzing tenant profiles...")
        
        tenant_profiles = {}
        
        # Ensure lease_deals is not None
        if not lease_deals:
            self.logger.warning("No lease deals data available for tenant analysis")
            self.intelligence_data["tenant_profiles"] = tenant_profiles
            return
        
        # Filter tenant companies (ensure v is not None)
        tenant_companies = {k: v for k, v in companies.items() if v and v.get("company_type") == "tenant"}
        
        for company_id, company in tenant_companies.items():
            # Find related lease deals
            company_lease_deals = []
            for lease_deal_id, lease_deal in lease_deals.items():
                if not lease_deal:  # Skip None lease deals
                    continue
                tenant_info = lease_deal.get("tenant_info", {})
                if tenant_info and tenant_info.get("Name") == company.get("name"):
                    company_lease_deals.append(lease_deal)
            
            profile = {
                "company_id": company_id,
                "company_name": company.get("name", "Unknown"),
                "industry": company.get("industry"),
                "company_size": self._classify_company_size(company),
                "lease_deals": company_lease_deals,
                "lease_expiration_analysis": self._analyze_lease_expirations(company_lease_deals),
                "expansion_indicators": self._analyze_expansion_indicators(company, company_lease_deals),
                "financial_indicators": self._extract_tenant_financial_indicators(company),
                "opportunity_type": self._classify_tenant_opportunity_type(company, company_lease_deals),
                "targeting_score": 0,
                "analysis_timestamp": datetime.now().isoformat()
            }
            
            profile["targeting_score"] = self._calculate_tenant_opportunity_score(profile)
            tenant_profiles[company_id] = profile
        
        self.intelligence_data["tenant_profiles"] = tenant_profiles
        self.logger.info(f"Analyzed {len(tenant_profiles)} tenant profiles")
    
    def _analyze_lease_expirations(self, lease_deals: List) -> Dict:
        """Analyze lease expiration timing for opportunity identification"""
        expiration_analysis = {
            "upcoming_expirations": [],
            "expiration_timeline": {},
            "total_expiring_sf": 0,
            "average_lease_term": 0
        }
        
        current_date = datetime.now()
        cutoff_date = current_date + timedelta(days=self.config["thresholds"]["lease_expiration_window_months"] * 30)
        
        for lease_deal in lease_deals:
            tenant_info = lease_deal.get("tenant_info", {})
            
            # Extract lease expiration information
            # This would need to be enhanced based on actual data structure
            lease_info = lease_deal.get("lease_info", {})
            
            # Placeholder for expiration analysis
            # In production, would parse actual lease expiration dates
            expiration_analysis["upcoming_expirations"].append({
                "lease_deal_id": lease_deal.get("lease_deal_id"),
                "property_id": lease_deal.get("property_id"),
                "tenant_name": tenant_info.get("Name"),
                "estimated_sf": tenant_info.get("AreaPerEmployee", {}).get("Raw", 0)
            })
        
        return expiration_analysis
    
    def _classify_company_size(self, company: Dict) -> str:
        """Classify company by size indicators"""
        employee_count = company.get("employee_count", {}).get("Raw", 0)
        location_count = company.get("location_count", {}).get("Raw", 0)
        
        if employee_count >= 1000 or location_count >= 50:
            return "enterprise"
        elif employee_count >= 100 or location_count >= 10:
            return "mid_market"
        elif employee_count >= 25 or location_count >= 3:
            return "small_business"
        else:
            return "micro_business"
    
    def _identify_investment_funds(self, companies: Dict, relationships: List):
        """Identify and analyze investment funds and their portfolios"""
        self.logger.info("Identifying investment funds...")
        
        fund_profiles = {}
        
        # Fund identification keywords
        fund_keywords = ["fund", "capital", "investment", "reit", "trust", "asset", "portfolio", "equity"]
        
        for company_id, company in companies.items():
            company_name = company.get("name", "").lower()
            
            # Check if company matches fund patterns
            is_fund = any(keyword in company_name for keyword in fund_keywords)
            
            if is_fund:
                # Count properties in portfolio
                property_count = len([r for r in relationships 
                                    if r.get("company_id") == company_id 
                                    and r.get("relationship_type") == "landlord_property"])
                
                if property_count >= 2:  # Minimum threshold for fund classification
                    fund_profile = {
                        "fund_id": company_id,
                        "fund_name": company.get("name"),
                        "fund_type": self._classify_fund_type(company_name),
                        "property_count": property_count,
                        "investment_strategy": self._infer_investment_strategy(company),
                        "portfolio_properties": [r["property_id"] for r in relationships 
                                               if r.get("company_id") == company_id],
                        "activity_indicators": self._analyze_fund_activity(company_id, relationships),
                        "analysis_timestamp": datetime.now().isoformat()
                    }
                    
                    fund_profiles[company_id] = fund_profile
        
        self.intelligence_data["investment_funds"] = fund_profiles
        self.logger.info(f"Identified {len(fund_profiles)} investment funds")
    
    def _classify_fund_type(self, fund_name: str) -> str:
        """Classify investment fund by type"""
        if "reit" in fund_name:
            return "reit"
        elif "pension" in fund_name or "retirement" in fund_name:
            return "pension_fund"
        elif "equity" in fund_name or "pe" in fund_name:
            return "private_equity"
        elif "family" in fund_name or "office" in fund_name:
            return "family_office"
        elif "sovereign" in fund_name:
            return "sovereign_wealth"
        else:
            return "investment_fund"
    
    def _classify_contact_intelligence(self, contacts: Dict, companies: Dict):
        """Classify contacts by role and decision-making authority"""
        self.logger.info("Classifying contact intelligence...")
        
        contact_intelligence = {}
        
        for contact_id, contact in contacts.items():
            title = contact.get("title", "").lower()
            role = contact.get("role", "")
            
            intelligence = {
                "contact_id": contact_id,
                "name": contact.get("name"),
                "title": contact.get("title"),
                "company_id": contact.get("company_id"),
                "decision_authority": self._classify_decision_authority(title),
                "contact_role_type": self._classify_contact_role(title, role),
                "communication_channels": self._extract_communication_channels(contact),
                "influence_score": self._calculate_influence_score(contact, title),
                "targeting_priority": "medium",
                "analysis_timestamp": datetime.now().isoformat()
            }
            
            intelligence["targeting_priority"] = self._classify_contact_priority(intelligence)
            contact_intelligence[contact_id] = intelligence
        
        self.intelligence_data["contact_intelligence"] = contact_intelligence
        self.stats["contacts_classified"] = len(contact_intelligence)
        self.logger.info(f"Classified {len(contact_intelligence)} contacts")
    
    def _classify_decision_authority(self, title: str) -> str:
        """Classify decision-making authority level"""
        title_lower = title.lower()
        
        # C-level and senior executives
        if any(keyword in title_lower for keyword in ["ceo", "president", "owner", "principal", "partner"]):
            return "final_decision_maker"
        elif any(keyword in title_lower for keyword in ["cfo", "coo", "cto", "vp", "vice president"]):
            return "senior_decision_maker"
        elif any(keyword in title_lower for keyword in ["director", "manager", "head"]):
            return "department_decision_maker"
        elif any(keyword in title_lower for keyword in ["analyst", "coordinator", "specialist"]):
            return "influencer"
        else:
            return "unknown"
    
    def _classify_contact_role(self, title: str, role: str) -> str:
        """Classify contact role in real estate context"""
        title_lower = title.lower()
        role_lower = role.lower()
        
        if "landlord" in role_lower or "owner" in role_lower:
            return "property_owner"
        elif "tenant" in role_lower:
            return "tenant_representative"
        elif any(keyword in title_lower for keyword in ["broker", "agent", "leasing"]):
            return "broker_agent"
        elif any(keyword in title_lower for keyword in ["property manager", "asset manager"]):
            return "property_manager"
        else:
            return "general_contact"
    
    def _identify_market_opportunities(self, companies: Dict, properties: Dict, lease_deals: Dict):
        """Identify market timing and investment opportunities"""
        self.logger.info("Identifying market opportunities...")
        
        opportunities = {
            "distressed_assets": [],
            "expansion_opportunities": [],
            "acquisition_targets": [],
            "lease_renewal_opportunities": [],
            "market_timing_signals": []
        }
        
        # Analyze properties for opportunity signals
        for property_id, property_data in properties.items():
            market_conditions = property_data.get("market_conditions", {})
            
            # Identify potential distressed assets
            vacancy_data = market_conditions.get("vacancyRate", {})
            if vacancy_data:
                subject_vacancy = vacancy_data.get("subjectProperty", {}).get("value", 0)
                market_vacancy = vacancy_data.get("market", {}).get("value", 0)
                
                if subject_vacancy > market_vacancy * 1.5:  # 50% higher than market
                    opportunities["distressed_assets"].append({
                        "property_id": property_id,
                        "opportunity_type": "high_vacancy",
                        "subject_vacancy": subject_vacancy,
                        "market_vacancy": market_vacancy,
                        "opportunity_score": self._calculate_distress_score(subject_vacancy, market_vacancy)
                    })
        
        # Identify expansion opportunities from lease deals
        tenant_space_usage = defaultdict(list)
        for lease_deal_id, lease_deal in lease_deals.items():
            tenant_info = lease_deal.get("tenant_info", {})
            tenant_name = tenant_info.get("Name")
            if tenant_name:
                space_info = {
                    "lease_deal_id": lease_deal_id,
                    "property_id": lease_deal.get("property_id"),
                    "area_occupied": tenant_info.get("AreaPerEmployee", {}).get("Raw", 0)
                }
                tenant_space_usage[tenant_name].append(space_info)
        
        # Find tenants with growing space requirements
        for tenant_name, spaces in tenant_space_usage.items():
            if len(spaces) > 1:
                # Sort by lease deal ID (proxy for time)
                spaces.sort(key=lambda x: x["lease_deal_id"])
                
                # Check for expansion pattern
                if len(spaces) >= 2:
                    recent_space = spaces[-1]["area_occupied"]
                    older_space = spaces[0]["area_occupied"]
                    
                    if recent_space > older_space * 1.2:  # 20% growth
                        opportunities["expansion_opportunities"].append({
                            "tenant_name": tenant_name,
                            "growth_rate": (recent_space - older_space) / older_space,
                            "current_space": recent_space,
                            "opportunity_type": "tenant_expansion",
                            "opportunity_score": min((recent_space - older_space) / older_space * 10, 10)
                        })
        
        self.intelligence_data["market_opportunities"] = opportunities
        total_opportunities = sum(len(opp_list) for opp_list in opportunities.values())
        self.stats["opportunities_identified"] = total_opportunities
        self.logger.info(f"Identified {total_opportunities} market opportunities")
    
    def _analyze_timing_opportunities(self, lease_deals: Dict):
        """Analyze timing-based opportunities for lead generation"""
        self.logger.info("Analyzing timing opportunities...")
        
        timing_opportunities = {
            "immediate_opportunities": [],  # 0-6 months
            "short_term_opportunities": [], # 6-12 months
            "medium_term_opportunities": [], # 12-24 months
            "timing_score_distribution": defaultdict(int)
        }
        
        current_date = datetime.now()
        
        for lease_deal_id, lease_deal in lease_deals.items():
            tenant_info = lease_deal.get("tenant_info", {})
            
            # Create timing opportunity record
            opportunity = {
                "lease_deal_id": lease_deal_id,
                "property_id": lease_deal.get("property_id"),
                "tenant_name": tenant_info.get("Name"),
                "opportunity_type": "lease_renewal",
                "urgency_score": 5,  # Default medium urgency
                "contact_availability": bool(lease_deal.get("contact_info")),
                "space_size": tenant_info.get("AreaPerEmployee", {}).get("Raw", 0),
                "analysis_timestamp": datetime.now().isoformat()
            }
            
            # Categorize by timing (placeholder logic - would use actual lease expiration dates)
            # For now, distribute opportunities across timing buckets
            lease_deal_hash = hash(lease_deal_id) % 3
            
            if lease_deal_hash == 0:
                opportunity["urgency_score"] = 8
                timing_opportunities["immediate_opportunities"].append(opportunity)
            elif lease_deal_hash == 1:
                opportunity["urgency_score"] = 6
                timing_opportunities["short_term_opportunities"].append(opportunity)
            else:
                opportunity["urgency_score"] = 4
                timing_opportunities["medium_term_opportunities"].append(opportunity)
            
            timing_opportunities["timing_score_distribution"][opportunity["urgency_score"]] += 1
        
        self.intelligence_data["timing_opportunities"] = timing_opportunities
        self.logger.info(f"Analyzed timing opportunities across {len(lease_deals)} lease deals")
    
    def _calculate_portfolio_metrics(self, companies: Dict, relationships: List, properties: Dict):
        """Calculate comprehensive portfolio analysis"""
        self.logger.info("Calculating portfolio metrics...")
        
        portfolio_analysis = {
            "portfolio_distribution": defaultdict(int),
            "size_categories": defaultdict(int),
            "geographic_analysis": defaultdict(int),
            "performance_benchmarks": {}
        }
        
        # Analyze portfolio sizes
        company_property_counts = defaultdict(int)
        for relationship in relationships:
            if relationship.get("relationship_type") == "landlord_property":
                company_id = relationship["company_id"]
                company_property_counts[company_id] += 1
        
        # Categorize portfolios
        for company_id, property_count in company_property_counts.items():
            if property_count >= 20:
                portfolio_analysis["size_categories"]["large_portfolio"] += 1
            elif property_count >= 10:
                portfolio_analysis["size_categories"]["medium_portfolio"] += 1
            elif property_count >= 5:
                portfolio_analysis["size_categories"]["small_portfolio"] += 1
            else:
                portfolio_analysis["size_categories"]["individual_owner"] += 1
            
            portfolio_analysis["portfolio_distribution"][property_count] += 1
        
        # Performance benchmarking (simplified)
        portfolio_analysis["performance_benchmarks"] = {
            "total_portfolios": len(company_property_counts),
            "average_portfolio_size": sum(company_property_counts.values()) / len(company_property_counts) if company_property_counts else 0,
            "largest_portfolio": max(company_property_counts.values()) if company_property_counts else 0,
            "institutional_investors": portfolio_analysis["size_categories"]["large_portfolio"],
            "calculation_timestamp": datetime.now().isoformat()
        }
        
        self.intelligence_data["portfolio_analysis"] = dict(portfolio_analysis)
        self.stats["portfolios_analyzed"] = len(company_property_counts)
        self.logger.info(f"Analyzed {len(company_property_counts)} portfolios")
    
    # Helper methods
    def _extract_company_contacts(self, company_id: str, companies: Dict) -> List:
        """Extract available contact information for a company"""
        # This would be enhanced to pull from contact relationships
        return []
    
    def _analyze_investment_activity(self, company: Dict) -> Dict:
        """Analyze investment activity indicators"""
        return {
            "activity_level": "moderate",
            "investment_focus": "unknown",
            "recent_transactions": []
        }
    
    def _classify_targeting_priority(self, opportunity_score: float) -> str:
        """Classify targeting priority based on opportunity score"""
        if opportunity_score >= 8:
            return "high"
        elif opportunity_score >= 6:
            return "medium"
        else:
            return "low"
    
    def _analyze_expansion_indicators(self, company: Dict, lease_deals: List) -> Dict:
        """Analyze company expansion indicators"""
        return {
            "expansion_signal": "stable",
            "growth_indicators": [],
            "space_trend": "neutral"
        }
    
    def _extract_tenant_financial_indicators(self, company: Dict) -> Dict:
        """Extract tenant financial strength indicators"""
        return {
            "credit_quality": "unknown",
            "financial_strength": "moderate",
            "public_company": bool(company.get("stock_info"))
        }
    
    def _classify_tenant_opportunity_type(self, company: Dict, lease_deals: List) -> str:
        """Classify the type of tenant opportunity"""
        if len(lease_deals) > 1:
            return "expanding_tenant"
        else:
            return "standard_tenant"
    
    def _calculate_tenant_opportunity_score(self, profile: Dict) -> float:
        """Calculate tenant targeting opportunity score"""
        score = 5.0  # Base score
        
        # Company size bonus
        size_bonuses = {
            "enterprise": 3,
            "mid_market": 2,
            "small_business": 1,
            "micro_business": 0
        }
        score += size_bonuses.get(profile["company_size"], 0)
        
        # Multiple locations bonus
        if len(profile["lease_deals"]) > 1:
            score += 2
        
        return min(score, 10.0)
    
    def _infer_investment_strategy(self, company: Dict) -> str:
        """Infer investment strategy from company characteristics"""
        company_name = company.get("name", "").lower()
        
        if "value" in company_name:
            return "value_add"
        elif "growth" in company_name:
            return "growth"
        elif "core" in company_name:
            return "core"
        else:
            return "diversified"
    
    def _analyze_fund_activity(self, fund_id: str, relationships: List) -> Dict:
        """Analyze fund investment activity patterns"""
        fund_properties = [r for r in relationships if r.get("company_id") == fund_id]
        
        return {
            "activity_level": "moderate",
            "investment_pace": "steady",
            "total_properties": len(fund_properties),
            "activity_score": min(len(fund_properties), 10)
        }
    
    def _extract_communication_channels(self, contact: Dict) -> List:
        """Extract available communication channels for contact"""
        channels = []
        
        if contact.get("email_address"):
            channels.append("email")
        if contact.get("phone_numbers"):
            channels.append("phone")
        if contact.get("contact_methods"):
            channels.extend([method.get("Method") for method in contact["contact_methods"]])
        
        return list(set(channels))
    
    def _calculate_influence_score(self, contact: Dict, title: str) -> float:
        """Calculate contact influence score"""
        base_score = 5.0
        
        # Title-based scoring
        title_lower = title.lower()
        if any(keyword in title_lower for keyword in ["ceo", "president", "owner"]):
            base_score += 3
        elif any(keyword in title_lower for keyword in ["vp", "director", "manager"]):
            base_score += 2
        elif any(keyword in title_lower for keyword in ["senior", "lead"]):
            base_score += 1
        
        # Communication availability bonus
        if contact.get("email_address"):
            base_score += 1
        if contact.get("phone_numbers"):
            base_score += 0.5
        
        return min(base_score, 10.0)
    
    def _classify_contact_priority(self, intelligence: Dict) -> str:
        """Classify contact targeting priority"""
        influence_score = intelligence["influence_score"]
        decision_authority = intelligence["decision_authority"]
        
        if influence_score >= 8 and decision_authority in ["final_decision_maker", "senior_decision_maker"]:
            return "high"
        elif influence_score >= 6:
            return "medium"
        else:
            return "low"
    
    def _calculate_distress_score(self, subject_vacancy: float, market_vacancy: float) -> float:
        """Calculate distress score for opportunity identification"""
        if market_vacancy == 0:
            return 5.0
        
        ratio = subject_vacancy / market_vacancy
        return min(ratio * 2, 10.0)  # Cap at 10
    
    def save_intelligence_data(self, output_dir: str) -> str:
        """Save processed intelligence data to files"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save intelligence components
        intelligence_files = {
            f"landlord_profiles_{timestamp}.json": self.intelligence_data["landlord_profiles"],
            f"tenant_profiles_{timestamp}.json": self.intelligence_data["tenant_profiles"],
            f"investment_funds_{timestamp}.json": self.intelligence_data["investment_funds"],
            f"contact_intelligence_{timestamp}.json": self.intelligence_data["contact_intelligence"],
            f"market_opportunities_{timestamp}.json": self.intelligence_data["market_opportunities"],
            f"timing_opportunities_{timestamp}.json": self.intelligence_data["timing_opportunities"],
            f"portfolio_analysis_{timestamp}.json": self.intelligence_data["portfolio_analysis"]
        }
        
        for filename, data in intelligence_files.items():
            file_path = output_path / filename
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False, default=str)
            self.logger.info(f"Saved {filename} with {len(data)} records")
        
        # Save processing summary
        summary = {
            "processing_timestamp": timestamp,
            "intelligence_summary": {
                "landlord_profiles": len(self.intelligence_data["landlord_profiles"]),
                "tenant_profiles": len(self.intelligence_data["tenant_profiles"]),
                "investment_funds": len(self.intelligence_data["investment_funds"]),
                "contact_intelligence": len(self.intelligence_data["contact_intelligence"]),
                "total_opportunities": sum(
                    len(opportunities) if isinstance(opportunities, (list, dict)) else 1 
                    for opportunities in self.intelligence_data["market_opportunities"].values()
                )
            },
            "processing_stats": self.stats,
            "configuration": self.config
        }
        
        summary_path = output_path / f"intelligence_summary_{timestamp}.json"
        with open(summary_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False, default=str)
        
        self.logger.info(f"Market intelligence data saved to {output_path}")
        return str(output_path)