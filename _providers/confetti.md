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
- description: Confetti platform API providing access to design generation and project management.
  name: Confetti API
  slug: confetti-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/confetti/plans/confetti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/confetti-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/confetti/llms/confetti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/confetti-llms.txt
- group: agent
  href: https://artifacts.apis.io/confetti/well-known/confetti-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/confetti-well-known.yml
- group: other
  href: https://artifacts.apis.io/confetti/hosts/confetti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/confetti-hosts.yml
- group: other
  href: https://artifacts.apis.io/confetti/vendors/confetti-vendors.yml
  title: ''
  type: Vendors
  url: vendors/confetti-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://confetti.build/terms
- group: operate
  title: ''
  type: Support
  url: https://confetti.build/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://confetti.build/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://confetti.build/pricing
- group: start
  title: ''
  type: Login
  url: https://confetti.build/signin
- group: auth
  href: https://artifacts.apis.io/confetti/security/confetti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confetti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://confetti.build
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://confetti.build/openapi.json
  - status: 404
    url: https://confetti.build/openapi.yaml
  - status: 404
    url: https://confetti.build/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Confetti builds a platform that turns plain‑English ideas into CAD designs, fabrication files, parts plans and build instructions. It helps makers and hardware creators quickly prototype personal hardware projects by generating designs, sourcing components and providing step‑by‑step build guides.
image: https://confetti.build/opengraph-image
layout: provider
modified: '2026-12-14'
name: Confetti
nav: Providers
network: true
overview: 'Confetti is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Confetti''s developer surface includes support, pricing, and 10 more developer resources.'
plans:
- name: Confetti Plans Pricing
  plan_count: 5
  slug: confetti-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 18.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Confetti Domain Security
  slug: confetti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: confetti
tags:
- Company
website: https://confetti.build
---
