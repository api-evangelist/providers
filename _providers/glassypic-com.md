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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI-powered image optimization API
  name: GlassyPic API
  slug: glassypic-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/glassypic-com/plans/glassypic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glassypic-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/glassypic-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/glassypic-com/cli/glassypic-com-cli.yml
  title: ''
  type: CLI
  url: cli/glassypic-com-cli.yml
- group: design
  href: https://artifacts.apis.io/glassypic-com/conformance/glassypic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glassypic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glassypic-com/llms/glassypic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glassypic-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/glassypic-com/well-known/glassypic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glassypic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/glassypic-com/hosts/glassypic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glassypic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/glassypic-com/vendors/glassypic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glassypic-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glassypic.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glassypic.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://glassypic.com/login/?tab=register
- group: start
  title: ''
  type: DeveloperPortal
  url: https://glassypic.com/solutions/developer/
- group: auth
  href: https://artifacts.apis.io/glassypic-com/security/glassypic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glassypic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glassypic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://glassypic.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://glassypic.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://glassypic.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://glassypic.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://glassypic.com/docs/quickstart/
created: '2026-11-10'
description: GlassyPic provides AI-powered image preparation tools, including compression, upscaling, format conversion, and automatic alt‑text generation. The web service lets users drag‑and‑drop images to reduce file size up to 80%, enhance resolution with AI upscaling, and generate SEO‑friendly metadata, all without requiring signup.
image: https://glassypic.com/opengraph-image?f877993994245795
layout: provider
modified: '2026-11-10'
name: GlassyPic
nav: Providers
network: true
overview: 'GlassyPic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Image Processing, Artificial Intelligence, Compression, Upscaling, and SEO.


  GlassyPic''s developer surface includes CLI, documentation, API reference, pricing, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: GlassyPic Plans Pricing
  plan_count: 9
  slug: glassypic-com-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 31.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.95
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glassypic-com/glassypic-com-2026-12-08T212448.png
security:
- kind: domain-security
  name: GlassyPic Domain Security
  slug: glassypic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glassypic-com
tags:
- Image Processing
- Artificial Intelligence
- Compression
- Upscaling
- SEO
website: https://glassypic.com/
---
