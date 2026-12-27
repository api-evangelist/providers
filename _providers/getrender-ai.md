---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    idempotency: documented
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
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getrender-ai/plans/getrender-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getrender-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getrender-ai/conventions/getrender-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getrender-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/getrender-ai/conventions/getrender-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getrender-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getrender-ai/authentication/getrender-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getrender-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/getrender-ai/llms/getrender-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getrender-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getrender-ai/well-known/getrender-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getrender-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getrender-ai/hosts/getrender-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getrender-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getrender-ai/vendors/getrender-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getrender-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrender.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrender.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://getrender.ai/blog
- group: auth
  href: https://artifacts.apis.io/getrender-ai/security/getrender-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getrender-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrender.ai
- group: docs
  title: ''
  type: Documentation
  url: https://getrender.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://getrender.ai/docs/reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://getrender.ai/docs/getting-started/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://getrender.ai/pricing
coverage:
  checked: '2026-11-17'
  detail: Provider documentation is publicly available but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://getrender.ai/docs/reference/errors
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: GetRender provides AI-powered architectural rendering and design tools that transform sketches, photos, floor plans, and 3D models into realistic visualizations of buildings, interiors, and landscapes. Users can upload images or describe desired outcomes, select styles, and receive high-quality renders within minutes, supporting architects, designers, and studios in visualizing concepts quickly and efficiently.
image: https://getrender.ai/og.png
layout: provider
modified: '2026-11-16'
name: GetRender
nav: Providers
network: true
overview: 'GetRender is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Rendering, Architecture, and Design.


  GetRender''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, pricing, and 11 more developer resources.'
plans:
- name: GetRender Plans Pricing
  plan_count: 3
  slug: getrender-ai-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 24.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getrender-ai/getrender-ai-2026-12-08T212251.png
security:
- kind: authentication
  name: GetRender Authentication
  slug: getrender-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GetRender Domain Security
  slug: getrender-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getrender-ai
tags:
- Company
- Artificial Intelligence
- Rendering
- Architecture
- Design
website: https://getrender.ai
---
