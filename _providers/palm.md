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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/palm/security/palm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/palm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usepalm.com
- group: company
  title: ''
  type: About
  url: https://www.usepalm.com/about
- group: build
  title: ''
  type: Integrations
  url: https://www.usepalm.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.usepalm.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.usepalm.com/contact-us
- group: auth
  title: ''
  type: Security
  url: https://www.usepalm.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.usepalm.com/security
- group: auth
  href: https://artifacts.apis.io/palm/security/palm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/palm-trust-center.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usepalm.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usepalm.com/terms
- group: agent
  href: https://artifacts.apis.io/palm/llms/palm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/palm-llms.txt
- group: commercial
  href: https://artifacts.apis.io/palm/terms/palm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/palm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/palm/privacy/palm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/palm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/palm/compliance/palm-compliance.yml
  title: ''
  type: Attestations
  url: compliance/palm-compliance.yml
- group: other
  href: https://artifacts.apis.io/palm/eligibility/palm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/palm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/palm/ai-preferences/palm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/palm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/palm/data-license/palm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/palm-data-license.yml
created: '2026-07-17'
description: Palm is an AI cash flow forecasting platform for corporate treasury and finance teams. It sits above existing Treasury Management Systems (TMS) and ERPs, unifying visibility across cash positions and forecasting liquidity directly from bank and transaction data. Palm learns the timing and size of recurring cash flows from historical transactions to keep a rolling 13-week-and-longer forecast current automatically, and combines ERP data, bank transactions, and 25+ AI models to improve forecast accuracy by over 60%. The product spans AI cash forecasting, what-if scenario modeling, continuous forecast-vs-actual variance analysis, automated daily cash positioning across banks and currencies, surplus-cash investment identification, board-ready treasury reporting, and a "Pulse" anomaly-detection assistant. Palm is a speedinvest portfolio company. It integrates with TMS (Coupa, FIS, ION, Kyriba), banks (Citi, HSBC, J.P. Morgan), investment platforms, data warehouses, and ERPs (SAP,
  IFS), but does not publish a public developer API.
image: https://www.usepalm.com/opengraph-image?a2ac428887ff7627
layout: provider
modified: '2026-07-20'
name: Palm
nav: Providers
network: true
overview: 'Palm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Treasury, Cash Flow Forecasting, and Cash Management.


  Palm''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 17.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/palm/palm-2026-08-07T191323.png
security:
- kind: domain-security
  name: Palm Domain Security
  slug: palm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Palm Trust Center
  slug: palm-trust-center
  summary_line: SOC 2 Type II, GDPR
slug: palm
tags:
- Company
- Fintech
- Treasury
- Cash Flow Forecasting
- Cash Management
- Liquidity
- Finance
- Artificial Intelligence
- Corporate Finance
website: https://www.usepalm.com
---
