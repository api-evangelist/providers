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
- description: Enrichr provides a remote MCP server that renders web pages and returns design system data, assets, and analysis.
  name: Enrichr API
  slug: enrichr-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/enrichr-dev/plans/enrichr-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enrichr-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/enrichr-dev/llms/enrichr-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enrichr-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/enrichr-dev/well-known/enrichr-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enrichr-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/enrichr-dev/hosts/enrichr-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enrichr-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enrichr.dev/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enrichr.dev/privacy.html
- group: auth
  href: https://artifacts.apis.io/enrichr-dev/security/enrichr-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enrichr-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enrichr.dev/
- group: company
  title: ''
  type: Blog
  url: https://enrichr.dev/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://enrichr.dev/docs.html
- group: commercial
  title: ''
  type: Pricing
  url: https://enrichr.dev/pricing.html
- group: company
  title: ''
  type: About
  url: https://enrichr.dev/about/
- group: operate
  title: ''
  type: Support
  url: https://enrichr.dev/connect.html
coverage:
  checked: '2026-11-06'
  detail: GraphQL endpoint requires authentication (401) and MCP endpoint is gated, no public spec found.
  evidence:
  - status: 401
    url: https://enrichr.dev/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-06'
description: Enrichr is a remote MCP server that lets AI assistants like Claude, ChatGPT, Cursor, VS Code, Windsurf or Cline see the fully rendered web page, including fonts, colors, animation timings, WebGL shaders and 3D scenes. By connecting once, the assistant can request any URL and receive detailed rendering measurements, design system data, source maps, and a rebuild brief, enabling accurate site reconstruction beyond static HTML or screenshots. The service offers a free plan and aims to bridge the gap between AI perception and actual browser behavior.
image: https://enrichr.dev/video/enrichr-explainer-poster.jpg
layout: provider
modified: '2026-11-06'
name: Enrichr
nav: Providers
network: true
overview: 'Enrichr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Browser, Rendering, MCP, and Web.


  Enrichr''s developer surface includes engineering blog, documentation, pricing, support, and 9 more developer resources.'
plans:
- name: Enrichr Plans Pricing
  plan_count: 4
  slug: enrichr-dev-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.61
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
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
  name: Enrichr Domain Security
  slug: enrichr-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enrichr-dev
tags:
- Artificial Intelligence
- Browser
- Rendering
- MCP
- Web
website: https://enrichr.dev/
---
