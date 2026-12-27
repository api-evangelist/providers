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
- description: Public API information is not publicly documented; no machine‑readable contract was found.
  name: Karbon Card API
  slug: karbon-card-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/karbon-card/llms/karbon-card-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karbon-card-llms.txt
- group: other
  href: https://artifacts.apis.io/karbon-card/hosts/karbon-card-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karbon-card-hosts.yml
- group: other
  href: https://artifacts.apis.io/karbon-card/vendors/karbon-card-vendors.yml
  title: ''
  type: Vendors
  url: vendors/karbon-card-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.karboncard.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.karboncard.com/pricing-fees-help-centre
- group: company
  title: ''
  type: Blog
  url: https://www.karboncard.com/blog
- group: auth
  href: https://artifacts.apis.io/karbon-card/security/karbon-card-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karbon-card-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.karboncard.com/
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract was discovered despite public documentation pages.
  evidence:
  - status: 200
    url: https://www.karboncard.com/contact
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Karbon Business provides corporate cards and low‑cost international payment solutions for freelancers, SMEs, and Indian exporters. It enables businesses to collect international payments directly into Indian bank accounts within 24‑48 hours, with zero foreign‑exchange markup, transparent fees, and simple onboarding. The platform also offers prepaid and corporate cards, cash‑back rewards, and cloud‑cost discounts, aiming to simplify global finance for growing companies.
layout: provider
modified: '2026-12-17'
name: Karbon Business
nav: Providers
network: true
overview: 'Karbon Business is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Payments, Corporate Cards, B2B, and Fintech.


  Karbon Business'' developer surface includes signup flow, pricing, engineering blog, and 5 more developer resources.'
plans:
- name: Karbon Business Plans Pricing
  plan_count: 0
  slug: karbon-card-plans-pricing
random_paper: 12
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 10.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Karbon Business Domain Security
  slug: karbon-card-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: karbon-card
tags:
- Finance
- Payments
- Corporate Cards
- B2B
- Fintech
website: https://www.karboncard.com/
---
