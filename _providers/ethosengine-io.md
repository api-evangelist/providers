---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
    auth_clarity: open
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, no-sign-in remote MCP server (Streamable HTTP) that checks the public signals search engines and AI assistants use to judge brand credibility -- homepage structured data, Wikidata/Wikipedia entr
  name: Ethos Engine AI Visibility Checker MCP Server
  slug: ai-visibility-checker-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/ethosengine-io/rate-limits/ethosengine-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ethosengine-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ethosengine-io/plans/ethosengine-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ethosengine-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ethosengine-io/conventions/ethosengine-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ethosengine-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ethosengine-io/authentication/ethosengine-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ethosengine-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ethosengine-io/llms/ethosengine-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ethosengine-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ethosengine-io/mcp/ethosengine-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ethosengine-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ethosengine-io/hosts/ethosengine-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ethosengine-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ethosengine-io/vendors/ethosengine-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ethosengine-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ethosengine-io/security/ethosengine-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethosengine-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ethosengine.io/
- group: docs
  title: AI Visibility Checker MCP Server
  type: Documentation
  url: https://ethosengine.io/mcp
- group: company
  title: ''
  type: Blog
  url: https://ethosengine.io/insights
- group: other
  title: ''
  type: RSS
  url: https://ethosengine.io/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://ethosengine.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://ethosengine.io/app#signup
- group: company
  title: ''
  type: About
  url: https://ethosengine.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ethosengine.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ethosengine.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ethosengine/
created: '2026-12-25'
description: Ethos Engine, operated by RH LLC of Tampa, Florida, is a full-stack marketing and AI SEO agency for coaches, consultants and founder-led brands. It runs digital PR, SEO, answer-engine optimization (AEO/GEO) and Reddit programs, measured with its Digital Authority Score across AI visibility, press coverage, search presence, brand entity records and the brand's own domain. It also publishes a free remote MCP server, an AI visibility checker usable from Claude, ChatGPT and Cursor.
image: https://ethosengine.io/og.png
layout: provider
mcp_servers:
- description: Official remote MCP server published by Ethos Engine (Streamable HTTP, no sign-in). Tool list captured verbatim from a live tools/list response.
  name: Ethos Engine AI Visibility Checker MCP Server
  slug: ethos-engine-ai-visibility-checker-mcp-server
modified: '2026-12-25'
name: Ethos Engine
nav: Providers
network: true
overview: 'Ethos Engine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, SEO, AI Visibility, and Digital-PR.


  Ethos Engine''s developer surface includes authentication, documentation, engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: Ethos Engine Plans Pricing
  plan_count: 2
  slug: ethosengine-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Ethos Engine Rate Limits
  slug: ethosengine-io-rate-limits
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 24.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.84
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ethos Engine Authentication
  slug: ethosengine-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ethos Engine Domain Security
  slug: ethosengine-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ethosengine-io
tags:
- Company
- Marketing
- SEO
- AI Visibility
- Digital-PR
- Answer Engine Optimization
- MCP
website: https://ethosengine.io/
---
