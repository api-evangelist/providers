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
api_count: 1
apis:
- description: Video generation API allowing retailers to generate short videos from product images.
  name: VidCap AI
  slug: vidcap-ai
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/veesual/plans/veesual-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veesual-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/veesual/hosts/veesual-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veesual-hosts.yml
- group: other
  href: https://artifacts.apis.io/veesual/vendors/veesual-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veesual-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.veesual.ai/fr-fr/vto/media
- group: auth
  href: https://artifacts.apis.io/veesual/security/veesual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veesual-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veesual.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.veesual.ai/vto
- group: company
  title: ''
  type: Blog
  url: https://www.veesual.ai/vto/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veesual.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veesual.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veesual.ai/privacy
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documented API pages.
  evidence:
  - status: no-response
    url: https://api.veesual.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Veesual provides AI-powered video generation that automatically transforms static product images into short, engaging videos. Their platform, VidCap AI, enables retailers and brands to connect product feeds and create conversion‑lifting video content at scale without manual editing or complex workflows. The service emphasizes ease of use, offering a free trial and a “book a call” option for deeper integration, positioning itself as a cost‑effective solution for visual marketing automation.
image: https://www.veesual.ai/og/home.jpg
layout: provider
modified: '2026-12-17'
name: Veesual
nav: Providers
network: true
overview: 'Veesual is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Generation, Marketing Automation, E-Commerce, and Software-as-a-Service.


  Veesual''s developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Veesual Plans Pricing
  plan_count: 3
  slug: veesual-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 18.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.1
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veesual Domain Security
  slug: veesual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veesual
tags:
- Artificial Intelligence
- Video Generation
- Marketing Automation
- E-Commerce
- Software-as-a-Service
website: https://veesual.ai
---
