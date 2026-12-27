---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Revamp provides an API referenced in its documentation, but no machine‑readable contract was found.
  name: Revamp API
  slug: revamp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/revamp-dev/plans/revamp-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revamp-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/revamp-dev/llms/revamp-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revamp-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/revamp-dev/well-known/revamp-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revamp-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/revamp-dev/hosts/revamp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revamp-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/revamp-dev/vendors/revamp-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revamp-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revamp.dev/terms/
- group: operate
  title: ''
  type: Support
  url: https://revamp.dev/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revamp.dev/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://revamp.dev/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://revamp.dev/templates/news/
- group: other
  title: ''
  type: Leadership
  url: https://revamp.dev/team/
- group: docs
  title: ''
  type: Documentation
  url: https://revamp.dev/templates/documentation/
- group: auth
  href: https://artifacts.apis.io/revamp-dev/security/revamp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revamp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revamp.dev/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable.
  evidence:
  - status: 0
    url: https://api.revamp.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Revamp provides an AI-powered website redesign service that lets users paste their existing site URL and receive a fully redesigned version in minutes. The platform offers customization, publishing tools, and ongoing building features, targeting businesses looking to improve design, SEO, and conversion rates. Founded in 2024 and based in Albuquerque, NM, Revamp aims to streamline web redesign with artificial intelligence.
image: https://revamp.dev/ogImage.png
layout: provider
modified: '2026-11-23'
name: Revamp
nav: Providers
network: true
overview: 'Revamp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Web Design, Redesign, and Software-as-a-Service.


  Revamp''s developer surface includes support, pricing, documentation, and 11 more developer resources.'
plans:
- name: Revamp Plans Pricing
  plan_count: 9
  slug: revamp-dev-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: unknown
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
- kind: domain-security
  name: Revamp Domain Security
  slug: revamp-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revamp-dev
tags:
- Company
- Artificial Intelligence
- Web Design
- Redesign
- Software-as-a-Service
website: https://revamp.dev/
---
