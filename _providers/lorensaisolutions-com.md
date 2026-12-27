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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Loren's AI Solutions platform
  name: Loren's AI Solutions API
  slug: lorens-ai-solutions-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lorensaisolutions-com/plans/lorensaisolutions-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lorensaisolutions-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lorensaisolutions-com/hosts/lorensaisolutions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lorensaisolutions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lorensaisolutions-com/vendors/lorensaisolutions-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lorensaisolutions-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lorensaisolutions-com/security/lorensaisolutions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lorensaisolutions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lorensaisolutions.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lorensaisolutions.com/platform/
- group: commercial
  title: ''
  type: Pricing
  url: https://lorensaisolutions.com/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://lorensaisolutions.com/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lorensaisolutions.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lorensaisolutions.com/terms/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found at the API host.
  evidence:
  - status: dns_error
    url: https://api.lorensaisolutions.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Loren's AI Solutions provides AI-powered front‑desk and website services for local service businesses across the US. Their platform offers automated chat agents, voice call handling, missed‑call text‑back, appointment booking, and custom mobile‑first website builds. The company emphasizes rapid deployment, lead capture, and integrated automation to help businesses grow without missing leads.
layout: provider
modified: '2026-11-17'
name: Loren's AI Solutions
nav: Providers
network: true
overview: 'Loren''s AI Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Lead Generation, Web Development, and Local Business.


  Loren''s AI Solutions'' developer surface includes documentation, pricing, FAQ, and 7 more developer resources.'
plans:
- name: Loren's AI Solutions Plans Pricing
  plan_count: 4
  slug: lorensaisolutions-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lorensaisolutions-com/lorensaisolutions-com-2026-12-08T225325.png
security:
- kind: domain-security
  name: Loren's AI Solutions Domain Security
  slug: lorensaisolutions-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lorensaisolutions-com
tags:
- Artificial Intelligence
- Automation
- Lead Generation
- Web Development
- Local Business
website: https://lorensaisolutions.com/
---
