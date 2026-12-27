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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for WashLib on-demand car wash services (no public documentation found)
  name: WashLib API
  slug: washlib-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/washlib-com/llms/washlib-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/washlib-com-llms.txt
- group: other
  href: https://artifacts.apis.io/washlib-com/hosts/washlib-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/washlib-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/washlib-com/vendors/washlib-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/washlib-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.washlib.com/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.washlib.com/privacy
- group: auth
  href: https://artifacts.apis.io/washlib-com/security/washlib-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/washlib-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://washlib.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.washlib.com/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://www.washlib.com/blog
- group: company
  title: ''
  type: About
  url: https://www.washlib.com/about
coverage:
  checked: '2026-11-28'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is available; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://www.washlib.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WashLib provides on-demand car wash services across Paris and Île‑de‑France, allowing customers to book hand‑wash or automatic wash at a convenient location via web or mobile apps. The platform offers a network of partner car‑wash centers, real‑time availability, and options for home‑service washes. It emphasizes eco‑friendly cleaning, transparent pricing, and a seamless reservation experience for both private users and professional partners.
image: https://www.washlib.com/assets/images/hero/hero-homewash.webp
layout: provider
modified: '2026-11-28'
name: WashLib
nav: Providers
network: true
overview: 'WashLib is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Car Wash, On-Demand, Mobile App, Eco-friendly, and Paris.


  WashLib''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WashLib Domain Security
  slug: washlib-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: washlib-com
tags:
- Car Wash
- On-Demand
- Mobile App
- Eco-friendly
- Paris
website: https://washlib.com/
---
