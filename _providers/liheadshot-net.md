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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LiHeadshot provides a free photo check and AI‑generated LinkedIn‑ready profile pictures and matching banners from a single uploaded image.
  name: LiHeadshot API
  slug: liheadshot-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/liheadshot-net/plans/liheadshot-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liheadshot-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/liheadshot-net/llms/liheadshot-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liheadshot-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/liheadshot-net/well-known/liheadshot-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liheadshot-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/liheadshot-net/hosts/liheadshot-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/liheadshot-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/liheadshot-net/vendors/liheadshot-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/liheadshot-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/liheadshot-net/security/liheadshot-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liheadshot-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liheadshot.net
- group: docs
  title: ''
  type: Documentation
  url: https://liheadshot.net/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://liheadshot.net/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liheadshot.net/terms-of-service.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liheadshot.net/privacy-policy.md
- group: company
  title: ''
  type: Blog
  url: https://liheadshot.net/blog.md
- group: operate
  title: ''
  type: Support
  url: https://liheadshot.net/support.md
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI or other machine‑readable contract found despite public documentation.
  evidence:
  - status: 404
    url: https://liheadshot.net/openapi.json
  - status: 404
    url: https://liheadshot.net/openapi.yaml
  - status: 404
    url: https://liheadshot.net/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: LiHeadshot (liheadshot.net) provides a free photo check and AI‑generated LinkedIn‑ready profile pictures and matching banners from a single user‑uploaded image. Users receive a free quality assessment, then can generate role‑specific profile photos and custom banners, with credits purchasable for additional images. The service is independent, not affiliated with LinkedIn, and includes transparent credit pricing, refunds for failed generations, and data retention policies that delete uploads after 7 days and results after 30 days.
image: https://liheadshot.net/og.jpg
layout: provider
modified: '2026-12-23'
name: liheadshot.net
nav: Providers
network: true
overview: 'liheadshot.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Image Generation, LinkedIn, and Photo Editing.


  liheadshot.net''s developer surface includes documentation, pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: liheadshot.net Plans Pricing
  plan_count: 10
  slug: liheadshot-net-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: liheadshot.net Domain Security
  slug: liheadshot-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liheadshot-net
tags:
- Company
- Artificial Intelligence
- Image Generation
- LinkedIn
- Photo Editing
website: https://liheadshot.net
---
