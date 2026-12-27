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
    agent_card: flavored
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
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
  score: 26.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lerp-gallery/plans/lerp-gallery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lerp-gallery-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lerp-gallery/llms/lerp-gallery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lerp-gallery-llms.txt
- group: other
  href: https://artifacts.apis.io/lerp-gallery/a2a/lerp-gallery-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lerp-gallery-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lerp-gallery/well-known/lerp-gallery-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lerp-gallery-well-known.yml
- group: other
  href: https://artifacts.apis.io/lerp-gallery/hosts/lerp-gallery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lerp-gallery-hosts.yml
- group: other
  href: https://artifacts.apis.io/lerp-gallery/vendors/lerp-gallery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lerp-gallery-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lerp.gallery/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lerp.gallery/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lerp.gallery/pricing
- group: start
  title: ''
  type: Login
  url: https://lerp.gallery/signin
- group: auth
  href: https://artifacts.apis.io/lerp-gallery/security/lerp-gallery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lerp-gallery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lerp.gallery/
coverage:
  checked: '2026-11-15'
  detail: MCP endpoint https://api.lerp.gallery/mcp returns 401 Unauthorized, indicating API requires authentication.
  evidence:
  - status: 401
    url: https://api.lerp.gallery/mcp
  reason: auth-required
  state: gated
created: '2026-11-15'
description: Lerp Gallery provides a curated library of real website motion animations captured from live sites. Users can browse, filter, and download frame-by-frame motion data for design inspiration, AI training, or development. The platform offers collections, techniques, and agents to help integrate motion assets into projects, with pricing plans for individuals and teams.
image: https://lerp.gallery/og.png
layout: provider
modified: '2026-11-15'
name: Lerp Gallery
nav: Providers
network: true
overview: 'Lerp Gallery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Animation, Motion, Web, and Artificial Intelligence.


  Lerp Gallery''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Lerp Gallery Plans Pricing
  plan_count: 1
  slug: lerp-gallery-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/lerp-gallery/lerp-gallery-2026-12-08T224432.png
security:
- kind: domain-security
  name: Lerp Gallery Domain Security
  slug: lerp-gallery-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lerp-gallery
tags:
- Design
- Animation
- Motion
- Web
- Artificial Intelligence
website: https://lerp.gallery/
---
