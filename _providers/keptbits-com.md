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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/keptbits-com/plans/keptbits-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keptbits-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/keptbits-com/mcp/keptbits-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keptbits-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/keptbits-com/well-known/keptbits-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keptbits-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/keptbits-com/hosts/keptbits-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keptbits-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/keptbits-com/vendors/keptbits-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keptbits-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keptbits.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keptbits.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://keptbits.com/pricing
- group: start
  title: ''
  type: Login
  url: https://keptbits.com/login
- group: company
  title: ''
  type: Blog
  url: https://keptbits.com/blog
- group: auth
  href: https://artifacts.apis.io/keptbits-com/security/keptbits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keptbits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keptbits.com/
coverage:
  checked: '2026-11-13'
  detail: No machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found despite probing the API host and website.
  evidence:
  - status: 200
    url: https://keptbits.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Keptbits provides a platform that automatically extracts highlights from podcasts, streams, and long videos, generating captioned short clips ready for social sharing. Users can upload or link content, and the service uses speech-to-text and AI summarization to identify key moments, producing vertical video snippets with subtitles. The tool aims to help creators repurpose long-form media into engaging short-form content for platforms like TikTok, Instagram Reels, and YouTube Shorts, saving time and expanding audience reach.
image: https://keptbits.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at keptbits.com.
  name: Keptbits MCP Server
  slug: keptbits-com-mcp-yml
modified: '2026-11-13'
name: Keptbits
nav: Providers
network: true
overview: 'Keptbits is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Podcasts, Artificial Intelligence, Content Creation, and Social Media.


  Keptbits'' developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Keptbits Plans Pricing
  plan_count: 3
  slug: keptbits-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.82
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/keptbits-com/keptbits-com-2026-12-08T222626.png
security:
- kind: domain-security
  name: Keptbits Domain Security
  slug: keptbits-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keptbits-com
tags:
- Video
- Podcasts
- Artificial Intelligence
- Content Creation
- Social Media
- Company
website: https://keptbits.com/
---
