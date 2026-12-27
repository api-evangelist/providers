---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/homie/plans/homie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/homie-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/homie/llms/homie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homie-llms.txt
- group: other
  href: https://artifacts.apis.io/homie/hosts/homie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homie-hosts.yml
- group: other
  href: https://artifacts.apis.io/homie/vendors/homie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homie-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.homie.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.homie.com/press
- group: auth
  href: https://artifacts.apis.io/homie/security/homie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.homie.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.homie.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homie.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homie.com/legal/service-terms
- group: company
  title: ''
  type: Blog
  url: https://www.homie.com/blog
- group: company
  title: ''
  type: Careers
  url: https://www.homie.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.homie.com/contact
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be retrieved from api.homie.com or related hosts.
  evidence:
  - status: error
    url: https://api.homie.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Homie is a real‑estate technology company that helps buyers and sellers navigate the home‑ownership journey. Their mission is to bring equity and change to real estate by making buying or selling a home easier, faster, and more affordable. The platform offers tools for home search, pricing, financing, and a suite of resources to empower consumers, aiming to increase accessibility and fairness in the housing market.
layout: provider
modified: '2026-12-03'
name: Homie
nav: Providers
network: true
overview: 'Homie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Technology, Home Buying, Home Selling, and Equity.


  Homie''s developer surface includes pricing, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Homie Plans Pricing
  plan_count: 3
  slug: homie-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homie/homie-2026-12-08T214931.png
security:
- kind: domain-security
  name: Homie Domain Security
  slug: homie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: homie
tags:
- Real Estate
- Technology
- Home Buying
- Home Selling
- Equity
website: https://www.homie.com
---
