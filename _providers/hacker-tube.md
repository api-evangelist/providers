---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hacker-tube/llms/hacker-tube-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hacker-tube-llms.txt
- group: other
  href: https://artifacts.apis.io/hacker-tube/hosts/hacker-tube-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hacker-tube-hosts.yml
- group: other
  href: https://artifacts.apis.io/hacker-tube/vendors/hacker-tube-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hacker-tube-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hacker-tube.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hacker-tube.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://hacker-tube.com/sign-in
- group: auth
  href: https://artifacts.apis.io/hacker-tube/security/hacker-tube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hacker-tube-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hacker-tube.com
- group: docs
  title: ''
  type: Documentation
  url: https://hacker-tube.com/guide
- group: operate
  title: ''
  type: Support
  url: https://hacker-tube.com/contact
- group: company
  title: ''
  type: About
  url: https://hacker-tube.com/about
coverage:
  checked: '2026-12-02'
  detail: hacker-tube.com is a consumer video-discovery site whose guide, llms.txt and footer document no API, SDK or MCP server; its /api/ JSON routes are undocumented site internals disallowed in robots.txt, and /openapi.json returns 404.
  evidence:
  - status: 200
    url: https://hacker-tube.com/guide
  - status: 200
    url: https://hacker-tube.com/llms.txt
  - status: 404
    url: https://hacker-tube.com/openapi.json
  - status: 200
    url: https://hacker-tube.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: HackerTube AI is a free, independent discovery site for technical videos that have been discussed on Hacker News, built on Andrej Karpathy's public export of HN video mentions. Visitors search by title, creator or keyword, browse areas, topics and learning paths, read AI-assisted annotations of why each video was discussed, and follow links back to the original Hacker News conversations. It is a consumer website and publishes no developer API, SDK or MCP server.
image: https://hacker-tube.com/brand/social-card.png
layout: provider
modified: '2026-12-02'
name: HackerTube AI
nav: Providers
network: true
overview: 'HackerTube AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Community, Curated, Programming, and Artificial Intelligence.


  HackerTube AI''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hacker-tube/hacker-tube-2026-12-08T213717.png
security:
- kind: domain-security
  name: HackerTube AI Domain Security
  slug: hacker-tube-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hacker-tube
tags:
- Video
- Community
- Curated
- Programming
- Artificial Intelligence
- Science
website: https://hacker-tube.com
---
