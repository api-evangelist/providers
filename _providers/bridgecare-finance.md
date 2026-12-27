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
- group: company
  title: ''
  type: Website
  url: https://getbridgecare.com/
- group: company
  title: ''
  type: Blog
  url: https://getbridgecare.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://getbridgecare.com/talk-to-a-specialist/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbridgecare.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbridgecare.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/bridgecare-finance/security/bridgecare-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bridgecare-finance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bridgecare-finance/llms/bridgecare-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bridgecare-finance-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bridgecare-finance/terms/bridgecare-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bridgecare-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bridgecare-finance/privacy/bridgecare-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bridgecare-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bridgecare-finance/eligibility/bridgecare-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bridgecare-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bridgecare-finance/ai-preferences/bridgecare-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bridgecare-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bridgecare-finance/data-license/bridgecare-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bridgecare-finance-data-license.yml
created: '2026-07-17'
description: BridgeCare (getbridgecare.com) is an integrated, modular software platform for the early care and education (ECE) system. It gives state agencies, cities and counties, child care resource and referral organizations (CCR&Rs), nonprofits, and school districts one system to run Pre-K program administration, family navigation, coordinated eligibility and enrollment, centralized eligibility screening, licensing, workforce development, quality management (QRIS), grants management, subsidy administration, tri-share administration, and program assurance. The platform is used by 500,000+ families, 50,000+ providers, and 500+ counties. Founded in 2016 and headquartered in San Francisco, BridgeCare is backed by Techstars and was surfaced to the API Evangelist network as a Techstars portfolio company. BridgeCare operates an API host but publishes no public OpenAPI or developer documentation, so this profile is identity-only.
image: https://s3.us-west-2.amazonaws.com/craft-bridgecare/uploads/bridgecare7.jpg
layout: provider
modified: '2026-07-18'
name: BridgeCare Finance
nav: Providers
network: true
overview: 'BridgeCare Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Early Childhood Education, Childcare, Government, and GovTech.


  BridgeCare Finance''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bridgecare-finance/bridgecare-finance-2026-07-25T203811.png
security:
- kind: domain-security
  name: BridgeCare Finance Domain Security
  slug: bridgecare-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bridgecare-finance
tags:
- Company
- Early Childhood Education
- Childcare
- Government
- GovTech
- Education
- Eligibility & Enrollment
- Grants Management
- Subsidy Management
- Software-as-a-Service
website: https://getbridgecare.com/
---
