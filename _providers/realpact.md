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
  href: https://artifacts.apis.io/realpact/security/realpact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realpact-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realpact.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.realpact.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realpact.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realpact.ai/terms
- group: commercial
  href: https://artifacts.apis.io/realpact/terms/realpact-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/realpact-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/realpact/privacy/realpact-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/realpact-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/realpact/eligibility/realpact-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/realpact-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/realpact/ai-preferences/realpact-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/realpact-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/realpact/data-license/realpact-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/realpact-data-license.yml
created: '2026-07-17'
description: 'RealPact is a Y Combinator (Summer 2026) startup building an AI-native operating system for real estate brokerages. Its voice-enabled AI agents automate the operational work behind every deal: the Deed Agent retrieves county deed records and flags encumbrances, the Tax & Vision Agent uses computer vision to extract tax assessments and property details, the Property Agent consolidates ownership and property information, and the Transaction Agent auto-fills contracts, manages disclosures, coordinates signatures, and tracks compliance deadlines. The company aims to compress transaction workflows from hours to minutes for brokerages, with early customers including Four Seasons Sotheby''s International Realty and Black House Real Estate. Backed by Y Combinator and the LeapYear Fund, RealPact currently operates a customer-facing application and marketing site but publishes no public API, SDK, or developer program as of this profiling.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/realpact.png
layout: provider
modified: '2026-07-20'
name: RealPact
nav: Providers
network: true
overview: 'RealPact is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Artificial Intelligence, and AI Agents.


  RealPact''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.6
      score: 13.4
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/realpact/realpact-2026-09-02T153002.png
security:
- kind: domain-security
  name: RealPact Domain Security
  slug: realpact-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: realpact
tags:
- Company
- Real Estate
- PropTech
- Artificial Intelligence
- AI Agents
- Automation
- Brokerage
- Transaction Management
- Y Combinator
website: https://realpact.ai
---
