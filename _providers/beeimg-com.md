---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Image hosting API for uploading and managing images.
  name: BeeIMG API
  slug: beeimg-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/beeimg-com/rate-limits/beeimg-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beeimg-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beeimg-com/plans/beeimg-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beeimg-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/beeimg-com/authentication/beeimg-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beeimg-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/beeimg-com/errors/beeimg-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beeimg-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/beeimg-com/mcp/beeimg-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beeimg-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beeimg-com/well-known/beeimg-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beeimg-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/beeimg-com/hosts/beeimg-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beeimg-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/beeimg-com/vendors/beeimg-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beeimg-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beeimg.com/tos
- group: start
  title: ''
  type: Login
  url: https://beeimg.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BeeIMG
- group: auth
  href: https://artifacts.apis.io/beeimg-com/security/beeimg-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beeimg-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beeimg.com/
- group: company
  title: ''
  type: Blog
  url: https://beeimg.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://beeimg.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://beeimg.com/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beeimg.com/privacy
- group: commercial
  href: https://artifacts.apis.io/beeimg-com/terms/beeimg-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beeimg-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beeimg-com/privacy/beeimg-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beeimg-com-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://beeimg.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://beeimg.com/.well-known/skills/index.json
coverage:
  checked: '2026-11-02'
  detail: API documentation page is a JavaScript‑rendered single‑page app with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://beeimg.com/api/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: BeeIMG is a simple, fast, free unlimited image hosting and sharing solution created to fill up your image sharing needs. with real time image views and bandwidth stats. Most image hosts stop counting the moment someone embeds your image elsewhere. BeeIMG does not. Our custom-built serving layer counts every view at the network edge — whether someone visits your link directly or embeds it on a forum, blog, or social site.
image: https://i.beeimg.com/resources/icons/favicon-96x96.png
layout: provider
mcp_servers:
- description: Remote MCP server at beeimg.com.
  name: BeeIMG MCP Server
  slug: beeimg-com-mcp-yml
modified: '2026-11-02'
name: BeeIMG
nav: Providers
network: true
overview: 'BeeIMG is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Image Hosting, Free, Unlimited, Sharing, and Sri Lanka.


  BeeIMG''s developer surface includes authentication, engineering blog, documentation, API reference, and 17 more developer resources.'
plans:
- name: BeeIMG Plans Pricing
  plan_count: 3
  slug: beeimg-com-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: BeeIMG Rate Limits
  slug: beeimg-com-rate-limits
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 29.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.91
  coverage:
    artifact_dirs: 24
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 70.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sri-lanka
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BeeIMG Authentication
  slug: beeimg-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BeeIMG Domain Security
  slug: beeimg-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: beeimg-com
tags:
- Image Hosting
- Free
- Unlimited
- Sharing
- Sri Lanka
website: https://beeimg.com/
---
