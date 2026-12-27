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
  href: https://artifacts.apis.io/cashdirector/security/cashdirector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cashdirector-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cashdirector.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://s3-eu-west-1.amazonaws.com/landingi-editor-uploads/lvNybSwB/Polityka_prywatnosci_CD_com.pdf
- group: operate
  title: ''
  type: Support
  url: mailto:contact@cashdirector.com
- group: agent
  href: https://artifacts.apis.io/cashdirector/llms/cashdirector-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cashdirector-llms.txt
- group: other
  href: https://artifacts.apis.io/cashdirector/privacy/cashdirector-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cashdirector-privacy-policy.yml
created: '2026-07-17'
description: CashDirector is a fintech platform delivering AI-powered financial management for small businesses through a white-label, B2B2C partner model. It embeds banking and accounting automation directly into financial institutions' online banking platforms so banks can offer their SME clients a "beyond banking" daily digital business assistant. The platform automates invoicing, expense tracking, cash flow forecasting and receivables management, using AI and OCR to process financial documents automatically. It supports multibanking with minimal IT involvement and reports over 250,000 users across partnerships with six major European banks, positioning itself as Europe's first online accounting system with full banking integration. CashDirector is a Techstars portfolio company; it publishes no public developer portal or open API surface — integration is delivered privately to bank partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cashdirector.png
layout: provider
modified: '2026-07-18'
name: CashDirector
nav: Providers
network: true
overview: 'CashDirector is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, Cash Flow, and Banking.


  CashDirector''s developer surface includes support and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cashdirector/cashdirector-2026-07-25T204721.png
security:
- kind: domain-security
  name: CashDirector Domain Security
  slug: cashdirector-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cashdirector
tags:
- Company
- Fintech
- Accounting
- Cash Flow
- Banking
- Small Business
- Embedded Finance
- Financial Management
website: https://cashdirector.com/
---
