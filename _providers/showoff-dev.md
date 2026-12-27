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
- description: Showoff.dev provides an AI‑powered 3D mockup generator and launch‑video creation tool for app screenshots. Users can design scenes with real device frames, add camera motion, and export high‑quality i
  name: Showoff.dev API
  slug: showoffdev-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/showoff-dev/plans/showoff-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/showoff-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/showoff-dev/llms/showoff-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/showoff-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/showoff-dev/well-known/showoff-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/showoff-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/showoff-dev/hosts/showoff-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/showoff-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/showoff-dev/vendors/showoff-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/showoff-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://showoff.dev/login
- group: auth
  href: https://artifacts.apis.io/showoff-dev/security/showoff-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/showoff-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://showoff.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.showoff.dev/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://showoff.dev/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://showoff.dev/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://showoff.dev/en/privacy
- group: company
  title: ''
  type: About
  url: https://showoff.dev/en/about
- group: company
  title: ''
  type: Blog
  url: https://showoff.dev/en/blog
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found despite probing known endpoints and documentation pages.
  evidence:
  - status: 404
    url: https://api.showoff.dev/openapi.json
  - status: 200
    url: https://docs.showoff.dev/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Showoff.dev provides an AI‑powered 3D mockup generator and launch‑video creation tool for app screenshots. Users can design scenes with real device frames, add camera motion, and export high‑quality images or videos for app stores and marketing. The service runs in the browser and offers a Managed‑Content‑Platform (MCP) server for AI assistants like Claude, ChatGPT, and Cursor. It is operated by Ryvelia UG in Zwenkau, Germany, and monetized via subscription plans offering unlimited exports, higher resolutions, and AI‑enhanced features.
image: https://showoff.dev/marketing/og/showoff.jpg
layout: provider
modified: '2026-11-24'
name: Showoff.dev
nav: Providers
network: true
overview: 'Showoff.dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D mockup, App Store images, Launch Videos, and Browser editor.


  Showoff.dev''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Showoff.dev Plans Pricing
  plan_count: 2
  slug: showoff-dev-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.35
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Showoff.dev Domain Security
  slug: showoff-dev-domain-security
  summary_line: TLSv1.3
slug: showoff-dev
tags:
- 3D mockup
- App Store images
- Launch Videos
- Browser editor
website: https://showoff.dev/
---
