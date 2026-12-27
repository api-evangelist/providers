---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GuiaFlow API for creating interactive tours and demos.
  name: GuiaFlow API
  slug: guiaflow-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/guiaflow-pro/conformance/guiaflow-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guiaflow-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/guiaflow-pro/llms/guiaflow-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guiaflow-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/guiaflow-pro/well-known/guiaflow-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guiaflow-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/guiaflow-pro/hosts/guiaflow-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guiaflow-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/guiaflow-pro/vendors/guiaflow-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guiaflow-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/guiaflow-pro/authentication/guiaflow-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guiaflow-pro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/guiaflow-pro/security/guiaflow-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guiaflow-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guiaflow.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://guiaflow.pro/ajuda/api
- group: docs
  title: ''
  type: APIReference
  url: https://guiaflow.pro/ajuda/api
- group: commercial
  title: ''
  type: Pricing
  url: https://guiaflow.pro/
- group: operate
  title: ''
  type: Support
  url: https://guiaflow.pro/ajuda
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guiaflow.pro/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guiaflow.pro/privacidade
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://guiaflow.pro/openapi.json
  - status: null
    url: https://api.guiaflow.pro/v1/openapi.json
  - status: null
    url: https://app.guiaflow.pro/v1/openapi.json
  - status: 401
    url: https://api.guiaflow.pro/mcp
  - status: 401
    url: https://app.guiaflow.pro/mcp
  - status: 401
    url: https://api.guiaflow.pro/v1/graphql
  reason: partner-login
  state: gated
created: '2026-11-10'
description: GuiaFlow provides free interactive galleries and guides that help businesses showcase products, real estate, vehicles, and processes through visual step‑by‑step demos. Users can create galleries or guides without registration, using an open‑source MIT‑licensed editor, and optionally integrate AI‑generated text. The platform offers integrations with CRM and marketing tools, supports lead capture with GDPR‑compliant forms, and includes a Pro tier with analytics, custom branding, and advanced AI features. It targets agencies, product teams, consultants, and developers looking to create engaging, shareable demos without video production.
image: https://guiaflow.pro/brand/og-landing-v3.png
layout: provider
modified: '2026-11-10'
name: GuiaFlow
nav: Providers
network: true
overview: 'GuiaFlow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Interactive, Demo, No-Code, and Artificial Intelligence.


  GuiaFlow''s developer surface includes authentication, documentation, API reference, pricing, support, and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 20.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guiaflow-pro/guiaflow-pro-2026-12-08T213551.png
security:
- kind: authentication
  name: GuiaFlow Authentication
  slug: guiaflow-pro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GuiaFlow Domain Security
  slug: guiaflow-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guiaflow-pro
tags:
- Company
- Interactive
- Demo
- No-Code
- Artificial Intelligence
website: https://guiaflow.pro/
---
