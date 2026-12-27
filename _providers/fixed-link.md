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
- description: Create and manage short links programmatically.
  name: FixedLink API
  slug: fixedlink-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fixed-link/plans/fixed-link-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixed-link-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fixed-link/vocabulary/fixed-link-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fixed-link-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fixed-link/conformance/fixed-link-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixed-link-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fixed-link/llms/fixed-link-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixed-link-llms.txt
- group: agent
  href: https://artifacts.apis.io/fixed-link/well-known/fixed-link-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixed-link-well-known.yml
- group: other
  href: https://artifacts.apis.io/fixed-link/hosts/fixed-link-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixed-link-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixed-link/vendors/fixed-link-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixed-link-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://fixed.link/login
- group: auth
  href: https://artifacts.apis.io/fixed-link/security/fixed-link-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixed-link-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixed.link/
- group: docs
  title: ''
  type: Documentation
  url: https://fixed.link/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://fixed.link/api/v1/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://fixed.link/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixed.link/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixed.link/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://fixed.link/api/mcp
  - status: 200
    url: https://fixed.link/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FixedLink provides a short‑link service that guarantees persistent URLs. Users can create, manage, and repoint short links, customize social previews, and track analytics. The platform offers custom domains, QR code generation, and AI‑assisted slug creation, targeting marketers, startups, and developers. It includes a REST API with bearer‑token authentication, OpenAPI documentation, and tiered pricing from a free tier to enterprise plans.
image: https://fixed.link/og/home.png
layout: provider
modified: '2026-11-08'
name: FixedLink
nav: Providers
network: true
overview: 'FixedLink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, URL Shortening, Marketing, Analytics, and Custom Domains.


  FixedLink''s developer surface includes documentation, API reference, pricing, and 12 more developer resources.'
plans:
- name: FixedLink Plans Pricing
  plan_count: 3
  slug: fixed-link-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 23.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 50.3
    catalog_earned_first_party: 12.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fixed-link/fixed-link-2026-12-08T205731.png
security:
- kind: domain-security
  name: FixedLink Domain Security
  slug: fixed-link-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fixed-link
tags:
- Company
- URL Shortening
- Marketing
- Analytics
- Custom Domains
website: https://fixed.link/
---
