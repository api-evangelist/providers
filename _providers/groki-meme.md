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
- description: Groki provides meme generation API as described on the website.
  name: Groki Meme API
  slug: groki-meme-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/groki-meme/plans/groki-meme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groki-meme-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/groki-meme/llms/groki-meme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groki-meme-llms.txt
- group: agent
  href: https://artifacts.apis.io/groki-meme/well-known/groki-meme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groki-meme-well-known.yml
- group: other
  href: https://artifacts.apis.io/groki-meme/hosts/groki-meme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groki-meme-hosts.yml
- group: other
  href: https://artifacts.apis.io/groki-meme/vendors/groki-meme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groki-meme-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.groki.meme/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.groki.meme/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.groki.meme/pricing
- group: start
  title: ''
  type: Login
  url: https://www.groki.meme/login
- group: auth
  href: https://artifacts.apis.io/groki-meme/security/groki-meme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groki-meme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groki.meme/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.groki.meme/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Groki is an AI-powered meme factory that lets users create memes with automatically generated captions, a vast library of popular templates, realistic face‑swap technology, and image‑to‑video animation. The platform offers a free starter tier and tools for both casual creators and developers looking to integrate meme generation into their apps.
image: https://www.groki.meme/opengraph-image?50e1c070ed467a32
layout: provider
modified: '2026-11-10'
name: Groki
nav: Providers
network: true
overview: 'Groki is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Meme, Image Generation, Face Swap, and Animation.


  Groki''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Groki Plans Pricing
  plan_count: 3
  slug: groki-meme-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 17.9
      score: 8.3
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Groki Domain Security
  slug: groki-meme-domain-security
  summary_line: TLSv1.3 · DMARC
slug: groki-meme
tags:
- Artificial Intelligence
- Meme
- Image Generation
- Face Swap
- Animation
website: https://groki.meme/
---
