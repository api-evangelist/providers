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
- description: API referenced in pricing page, but no public contract found.
  name: Klano API
  slug: klano-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/klano-io/plans/klano-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klano-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/klano-io/llms/klano-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klano-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/klano-io/well-known/klano-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/klano-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/klano-io/hosts/klano-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/klano-io-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klano.io/datenschutz
- group: commercial
  title: ''
  type: Pricing
  url: https://klano.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.klano.io/login
- group: company
  title: ''
  type: Blog
  url: https://klano.io/blog
- group: auth
  href: https://artifacts.apis.io/klano-io/security/klano-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klano-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klano.io/
coverage:
  checked: '2026-12-25'
  detail: Pricing page lists API but no OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://klano.io/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Klano provides AI‑assisted content creation and publishing tools for local businesses in Germany, Austria and Switzerland. It writes, plans and publishes honest website content, helping companies appear in Google search and AI answers without relying on SEO tricks or link‑exchange schemes.
image: https://klano.io/og-image?v=10847cdcf7
layout: provider
modified: '2026-12-25'
name: Klano
nav: Providers
network: true
overview: 'Klano is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Klano''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Klano Plans Pricing
  plan_count: 3
  slug: klano-io-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 16.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Klano Domain Security
  slug: klano-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: klano-io
tags:
- Company
website: https://klano.io/
---
