---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/spot-runner/plans/spot-runner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spot-runner-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spot-runner/rate-limits/spot-runner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spot-runner-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.spotrunner.com/
- group: start
  title: ''
  type: Login
  url: https://advertiser.spotrunner.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spotrunner.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spotrunner.com/terms-and-coniditions
- group: agent
  href: https://artifacts.apis.io/spot-runner/mcp/spot-runner-mcp.yml
  title: Spot Runner Wix Site MCP
  type: MCPServer
  url: mcp/spot-runner-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spot-runner/llms/spot-runner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spot-runner-llms.txt
- group: auth
  href: https://artifacts.apis.io/spot-runner/security/spot-runner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spot-runner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spot-runner/authentication/spot-runner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spot-runner-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/10225
coverage:
  checked: '2026-08-13'
  detail: Spot Runner's entire public site is four Wix pages (home, terms, privacy, accessibility) with no developer portal, docs, spec or SDK anywhere; the advertiser portal's real backend at api.spotrunner.com/v1 is live (/health returns 200) but is the SaaS product's own private API, published nowhere, and the only public machine-readable surface is the Wix platform's Site MCP endpoint.
  evidence:
  - status: 200
    url: https://www.spotrunner.com/pages-sitemap.xml
  - status: 400
    url: https://www.spotrunner.com/openapi.json
  - status: 404
    url: https://api.spotrunner.com/openapi.json
  - status: 200
    url: https://api.spotrunner.com/health
  - status: 400
    url: https://www.spotrunner.com/.well-known/agent-card.json
  - status: 200
    url: https://www.spotrunner.com/_api/mcp
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Spot Runner is an AI-driven advertising technology company (backed by Battery Ventures) focused on contextual media planning for Connected TV (CTV) and online video. Its platform uses proprietary MicroModeling AI through tools such as ContextPlanner and ContextDeals to match advertiser creative to the most relevant, brand-suitable premium video ad opportunities across leading streaming networks, publishers, and TV OEMs, and to send Deal IDs directly to a buyer's DSP seat. Spot Runner also markets an "Agentic Agency" of multi-agent creative tooling for SMBs and DTC brands. The public surface is a marketing site plus an advertiser login portal; there is no published developer API, OpenAPI, or SDK. The site does expose a hosted Wix Site MCP endpoint for agentic AI access, advertised via its /llms.txt.
image: https://static.wixstatic.com/ficons/875226_5f83093056974a87a56d1050e1e3ee01~mv2.ico
layout: provider
mcp_servers:
- description: Remote MCP server at www.spotrunner.com over HTTP; 9 tools listed.
  name: Spot Runner Wix Site MCP
  slug: spot-runner
modified: '2026-08-13'
name: Spot Runner
nav: Providers
network: true
overview: 'Spot Runner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Connected TV, and CTV.


  Spot Runner''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: Spot Runner Plans Pricing
  plan_count: 0
  slug: spot-runner-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Spot Runner Rate Limits
  slug: spot-runner-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/spot-runner/spot-runner-2026-09-02T160549.png
security:
- kind: authentication
  name: Spot Runner Authentication
  slug: spot-runner-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Spot Runner Domain Security
  slug: spot-runner-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spot-runner
tags:
- Company
- Advertising
- AdTech
- Connected TV
- CTV
- Online Video
- Contextual Advertising
- AI Agents
- Media Planning
website: https://www.spotrunner.com/
---
