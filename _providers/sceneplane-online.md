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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sceneplane-online/plans/sceneplane-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sceneplane-online-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sceneplane-online/llms/sceneplane-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sceneplane-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/sceneplane-online/well-known/sceneplane-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sceneplane-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/sceneplane-online/hosts/sceneplane-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sceneplane-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/sceneplane-online/vendors/sceneplane-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sceneplane-online-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sceneplane-online/security/sceneplane-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sceneplane-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sceneplane.online/
- group: docs
  title: ''
  type: Documentation
  url: https://sceneplane.online/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sceneplane.online/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sceneplane.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sceneplane.online/privacy
- group: start
  title: ''
  type: SignUp
  url: https://sceneplane.online/signup
- group: start
  title: ''
  type: Login
  url: https://sceneplane.online/login
created: '2026-11-23'
description: Sceneplane provides AI‑powered 3D asset creation integrated with Blender. Users can generate, edit, and export 3D models in GLB, STL, and BLEND formats via an intuitive web interface. The platform offers a free tier with 30 compute minutes per month and paid plans starting at $9/month, targeting creators, designers, and developers who need quick visual assets for games, product demos, or virtual environments. Sceneplane emphasizes ease of use, no credit‑card sign‑up, and seamless integration with popular AI agents.
image: https://sceneplane.online/og.png
layout: provider
modified: '2026-11-23'
name: Sceneplane
nav: Providers
network: true
overview: 'Sceneplane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, 3D, Asset Generation, Blender, and Creative Tools.


  Sceneplane''s developer surface includes documentation, pricing, signup flow, and 10 more developer resources.'
plans:
- name: Sceneplane Plans Pricing
  plan_count: 4
  slug: sceneplane-online-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sceneplane Domain Security
  slug: sceneplane-online-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sceneplane-online
tags:
- Artificial Intelligence
- 3D
- Asset Generation
- Blender
- Creative Tools
website: https://sceneplane.online/
---
