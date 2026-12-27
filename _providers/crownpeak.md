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
api_count: 1
apis:
- description: Rezolve AI provides AI-powered commerce solutions but no public machine‑readable API specification was found.
  name: Rezolve AI API
  slug: rezolve-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/crownpeak/hosts/crownpeak-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crownpeak-hosts.yml
- group: other
  href: https://artifacts.apis.io/crownpeak/vendors/crownpeak-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crownpeak-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.rezolve.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rezolve.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.rezolve.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rezolve.com/
- group: auth
  href: https://artifacts.apis.io/crownpeak/security/crownpeak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crownpeak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rezolve.com/
- group: company
  title: ''
  type: About
  url: https://rezolve.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rezolve.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rezolve.com/terms-of-use/
coverage:
  checked: '2026-11-16'
  detail: The provider's website renders content via JavaScript, preventing machine‑readable API specs from being discovered.
  evidence:
  - status: 200
    url: https://rezolve.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Rezolve AI is a global commerce technology leader creating intelligent, agentic systems for enterprise brands. Their platform unifies conversational intelligence, product discovery, and instant checkout into one adaptive commerce engine that evolves with every interaction, supporting worldwide customers from offices in London, New York, and Austin.
image: https://rezolve.com/wp-content/uploads/2026/11/rzlv-commerce.png
layout: provider
modified: '2026-11-16'
name: Rezolve AI
nav: Providers
network: true
overview: 'Rezolve AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Infrastructure, Commerce, Discovery AI, Conversational AI, and Payments.


  Rezolve AI''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rezolve AI Domain Security
  slug: crownpeak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: crownpeak
tags:
- AI Infrastructure
- Commerce
- Discovery AI
- Conversational AI
- Payments
- Loyalty
- Data Intelligence
website: https://rezolve.com/
---
