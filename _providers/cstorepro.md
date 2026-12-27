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
  url: https://cstorepro.com
- group: company
  title: PDI Essentials (current brand)
  type: Website
  url: https://www.pdiessentials.com/
- group: agent
  href: https://artifacts.apis.io/cstorepro/llms/cstorepro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cstorepro-llms.txt
- group: auth
  href: https://artifacts.apis.io/cstorepro/security/cstorepro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cstorepro-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pdiessentials.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.pdiessentials.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://secure.cstorepro.com/EmagineNETCOSM/Login.aspx
- group: operate
  title: CSE Help Center
  type: Support
  url: http://help.cstorepro.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pdiessentials.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pditechnologies.com/privacy-policy/pdi-privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/cstorepro/terms/cstorepro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cstorepro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cstorepro/eligibility/cstorepro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cstorepro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cstorepro/ai-preferences/cstorepro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cstorepro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cstorepro/data-license/cstorepro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cstorepro-data-license.yml
created: '2026-07-17'
description: CStorePro is a convenience-store back-office and retail-management software platform for independent and chain c-store operators. Founded as CStorePro and later rebranded to CStore Essentials (CSE), it is now part of PDI Technologies and marketed as PDI Essentials. The platform provides back-office operations, pricebook and inventory management, lottery and fuel tracking, automated financial reporting and reconciliation, Skupos scan-data submission for tobacco manufacturer rebates, tobacco loyalty (Skupos Engage), and GasBuddy Business Pages reputation management. It connects directly to POS systems including Gilbarco, Verifone, and NCR for automatic sales and inventory sync. There is no public developer API or documented API program at this time; the product is delivered as a hosted web and mobile application.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cstorepro.png
layout: provider
modified: '2026-07-18'
name: CStorePro
nav: Providers
network: true
overview: 'CStorePro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Convenience Stores, Retail, Point-of-Sale, and Back Office.


  CStorePro''s developer surface includes pricing, signup flow, support, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cstorepro/cstorepro-2026-07-25T210844.png
security:
- kind: domain-security
  name: CStorePro Domain Security
  slug: cstorepro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cstorepro
tags:
- Company
- Convenience Stores
- Retail
- Point-of-Sale
- Back Office
- Fuel
- Scan Data
- Loyalty
- Financial Management
website: https://cstorepro.com
---
