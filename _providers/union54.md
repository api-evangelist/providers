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
- description: REST API, as described on Union54's marketing site, for issuing and managing virtual and physical debit cards, with optional Union54-provided store-of-value and authorization, card controls, spend lim
  name: Union54 Card Issuing API
  slug: card-issuing-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/union54/hosts/union54-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/union54-hosts.yml
- group: other
  href: https://artifacts.apis.io/union54/vendors/union54-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/union54-vendors.yml
- group: auth
  href: https://artifacts.apis.io/union54/security/union54-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/union54-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://union54.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/union54/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/weareunion54
created: '2026-12-24'
description: Union54 is a Zambian fintech (Y Combinator, first Zambian company in YC) that markets a card-issuing API for issuing virtual and physical debit cards under a customer's own brand without needing a bank partner or third-party processor, combining BIN sponsorship, authorization, processing, settlement and card fulfillment, with card controls, spend limits, team permissions, webhooks and a sandbox. Its marketing site still describes the API, but the developer documentation it links to (docs.union54.technology) and its dashboard no longer resolve in DNS.
layout: provider
modified: '2026-12-24'
name: Union54
nav: Providers
network: true
overview: Union54 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Card Issuing, Payments, Fintech, and Debit Cards.
random_paper: 18
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Union54 Domain Security
  slug: union54-domain-security
  summary_line: TLSv1.3
slug: union54
tags:
- Company
- Card Issuing
- Payments
- Fintech
- Debit Cards
- Banking as a Service
- Africa
website: https://union54.com
---
