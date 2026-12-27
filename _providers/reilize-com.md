---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real Estate Intelligence API providing property data, permits, sales, and government meeting transcripts via REST endpoints. Authentication via API key, free tier available.
  name: Reilize API
  slug: reilize-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/reilize-com/plans/reilize-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reilize-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/reilize-com/authentication/reilize-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reilize-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/reilize-com/llms/reilize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reilize-com-llms.txt
- group: other
  href: https://artifacts.apis.io/reilize-com/hosts/reilize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reilize-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reilize-com/vendors/reilize-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reilize-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reilize.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://reilize.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reilize.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://reilize.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://reilize.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://reilize.com/developers
- group: auth
  href: https://artifacts.apis.io/reilize-com/security/reilize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reilize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reilize.com/
coverage:
  checked: '2026-11-23'
  detail: API endpoints require an API key and authentication, and the OpenAPI spec is gated (401 responses).
  evidence:
  - status: 401
    url: https://api.reilize.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-22'
description: Reilize is an AI‑powered real‑estate intelligence platform focused on Pitt County, North Carolina. It aggregates public records, permits, sales history, and government meeting data to give local investors actionable insights via a conversational chatbot, REST API, and web portal. The service aims to democratize institutional‑grade market data for fix‑and‑flip, rental, and development professionals.
image: https://reilize.com/images/site/og-image.png
layout: provider
modified: '2026-11-22'
name: Reilize
nav: Providers
network: true
overview: 'Reilize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Artificial Intelligence, Data, Investment, and North Carolina.


  Reilize''s developer surface includes authentication, signup flow, pricing, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: Reilize Plans Pricing
  plan_count: 2
  slug: reilize-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 23.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Reilize Authentication
  slug: reilize-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Reilize Domain Security
  slug: reilize-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reilize-com
tags:
- Real Estate
- Artificial Intelligence
- Data
- Investment
- North Carolina
website: https://reilize.com/
---
