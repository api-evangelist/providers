---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 14
common:
- group: company
  title: ''
  type: Blog
  url: https://newsroom.evergy.com/newsroom
- group: auth
  href: https://artifacts.apis.io/westar-energy/security/westar-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westar-energy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/westar-energy
- group: other
  title: Evergy (formerly Westar Energy)
  type: SuccessorProfile
  url: https://www.evergy.com/
- group: start
  title: My Account Portal
  type: Portal
  url: https://www.evergy.com/manage-account/my-account
- group: docs
  title: ''
  type: Documentation
  url: https://www.evergy.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.evergy.com/integrations
created: '2026-03-24'
description: Westar Energy was the largest electric utility in Kansas, providing electric service to homes, businesses, and industries throughout Kansas before merging with Great Plains Energy in 2018 to form Evergy, Inc. As Evergy, the company continues to serve approximately 1.6 million customers in Kansas and Missouri with a focus on grid modernization, smart metering (AMI) through its Gridstream Connect IoT platform, and clean energy transformation including wind power and demand response programs.
features:
- description: Advanced Metering Infrastructure with Gridstream Connect IoT platform providing near real-time electricity usage data, outage detection, and remote meter reading for 1.6 million customers.
  name: Smart Metering (AMI)
- description: Customer-facing energy usage analytics and comparison tools enabling visibility into historical consumption, billing trends, and efficiency benchmarking.
  name: Energy Usage Data Access
- description: Smart meter-enabled time-of-use and demand-based rate programs providing price signals and automated demand response capabilities.
  name: Time-of-Use Rates
- description: Standardized NAESB ESPI energy usage data download capability allowing customers and third parties to access electricity consumption data in Green Button format.
  name: Green Button Data
- description: Distribution automation, substation digitization, high-voltage transmission upgrades, and distribution system modernization enabling smart grid operations and clean energy integration.
  name: Grid Modernization
- description: Net metering programs and interconnection services for distributed energy resources including rooftop solar and battery storage systems.
  name: Rooftop Solar Integration
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/westar-energy.png
integrations:
- description: 13-year contract for Gridstream Connect smart meter network management, software hosting, and field maintenance for AMI infrastructure.
  name: Landis+Gyr AMI
- description: Energy usage data standard compliance enabling customers to share electricity data with authorized third-party apps and services through standardized NAESB ESPI REST APIs.
  name: Green Button Alliance
- description: Integration with smart home devices and thermostats for demand response and energy efficiency programs.
  name: Smart Thermostat Programs
layout: provider
modified: '2026-10-06'
name: Westar Energy
nav: Providers
network: true
overview: 'Westar Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Utility, Energy, Smart Grid, Kansas, and AMI.


  Westar Energy''s developer surface includes engineering blog, developer portal, documentation, and 4 more developer resources.'
press:
- date: ''
  title: Press Releases
  url: https://indexarsolutions.com/category/press-releases/?cst&query-d959cd23-page=7
- date: ''
  title: eSmart Systems partners with Evergy to inspect their entire ...
  url: https://www.esmartsystems.com/news-and-resources/esmart-systems-partners-with-evergy-to-inspect-their-entire-transmission-line-system-utilizing-artificial-intelligence/
- date: ''
  title: Evergy Releases 2025 Results, Announces New Large ...
  url: https://investors.evergy.com/news-releases/news-release-details/evergy-releases-2025-results-announces-new-large-customers
- date: ''
  title: Westar Energy Inc Ks 8-K Earnings Release, Regulated Disclosure
  url: https://last10k.com/sec-filings/54507/0001193125-26-210269.htm
- date: ''
  title: Evergy Announces Second Quarter 2025 Results ...
  url: https://investors.evergy.com/news-releases/news-release-details/evergy-announces-second-quarter-2025-results-declares-quarterly
random_paper: 37
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 9.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/westar-energy/westar-energy-2026-06-20T201356.png
security:
- kind: domain-security
  name: Westar Energy Domain Security
  slug: westar-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: westar-energy
tags:
- Electric Utility
- Energy
- Smart Grid
- Kansas
- AMI
- Evergy
- Utilities
- Fortune 1000
use_cases:
- description: Access granular electricity consumption data for homes and businesses to identify energy waste and optimize usage patterns.
  name: Energy Usage Monitoring
- description: Participate in utility demand response programs through smart thermostat and device control integrations using time-of-use pricing.
  name: Demand Response
- description: Connect distributed energy resources including rooftop solar and battery systems to the grid through standardized interconnection and net metering programs.
  name: Solar and DER Integration
- description: Access interval meter data for commercial and industrial customers to support energy management systems, sustainability reporting, and operational efficiency programs.
  name: Business Energy Management
website: https://www.evergy.com/manage-account/my-account
---
