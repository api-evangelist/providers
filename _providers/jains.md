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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/jains/security/jains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jains.com
- group: company
  title: ''
  type: About
  url: https://www.jains.com/Company/about_us.htm
- group: other
  title: ''
  type: Products
  url: https://www.jains.com/PS/index.htm
- group: company
  title: ''
  type: Blog
  url: https://www.jains.com/Company/news/news.htm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jains.com/Company/privacy_policy.htm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jains.com/Company/Terms_Conditions.htm
- group: company
  title: ''
  type: Careers
  url: https://www.jains.com/Company/jobs.htm
- group: company
  title: ''
  type: Investors
  url: https://www.jains.com/Company/investor/index.php
- group: operate
  title: ''
  type: Contact
  url: https://www.jains.com/Reachus/reachus.htm
- group: agent
  href: https://artifacts.apis.io/jains/llms/jains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jains-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jains/terms/jains-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jains-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jains/privacy/jains-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jains-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jains/eligibility/jains-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jains-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jains/data-license/jains-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jains-data-license.yml
created: '2026-07-17'
description: Jain Irrigation Systems Ltd (JISL) is a global agri-industrial conglomerate headquartered in Jalgaon, Maharashtra, India, and is widely cited as the world's largest micro-irrigation company. Founded in 1963 by Padma Shri recipient Bhavarlal Jain under the slogan "More Crop Per Drop," the company manufactures drip and sprinkler irrigation systems, PVC/HDPE/PP and plumbing piping, rigid and foam plastic sheets, solar pumping and photovoltaic systems, tissue-culture planting material, greenhouses and protected cultivation, and processed foods. JISL operates 33 manufacturing bases across four continents, serves 126+ countries through 11,000+ dealers, is listed on the BSE and NSE, and reports turnover exceeding USD 1.2 billion. The company publishes a structured llms.txt for AI crawlers but exposes no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jains.png
layout: provider
modified: '2026-07-19'
name: Jain Irrigation Systems
nav: Providers
network: true
overview: 'Jain Irrigation Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Irrigation, Micro Irrigation, and Drip Irrigation.


  Jain Irrigation Systems'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jains/jains-2026-07-25T223045.png
security:
- kind: domain-security
  name: Jain Irrigation Systems Domain Security
  slug: jains-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jains
tags:
- Company
- Agriculture
- Irrigation
- Micro Irrigation
- Drip Irrigation
- Piping
- Plastics
- Solar Energy
- Tissue Culture
- Food Processing
- Manufacturing
- India
- AgTech
website: https://www.jains.com
---
