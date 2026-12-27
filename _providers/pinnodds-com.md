---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: pinnodds-com Agentic Access
  operation_count: 8
  slug: pinnodds-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://pinnodds.com
  baseurl_source: declared
  description: The Drops API from pinnodds-com — 1 operation(s) for drops.
  name: pinnodds-com Drops API
  phrasing_intents:
  - id: getDrops
    intent: Pull recent odds drops
    question: Which bets have dropped in price recently?
  phrasing_ops: 1
  slug: pinnodds-com-drops-api
- baseURL: https://pinnodds.com
  baseurl_source: declared
  description: The Health API from pinnodds-com — 1 operation(s) for health.
  name: pinnodds-com Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the Pinnacle odds service status
    question: Is the Pinnacle odds service up and responding?
  phrasing_ops: 1
  slug: pinnodds-com-health-api
- baseURL: https://pinnodds.com
  baseurl_source: declared
  description: The Kit API from pinnodds-com — 5 operation(s) for kit.
  name: pinnodds-com Kit API
  phrasing_intents:
  - id: getMarkets
    intent: Get live or prematch markets for a sport
    question: What are the live markets for a sport right now?
  - id: getDetails
    intent: Get details of one live event
    question: What are the details of a single live event?
  - id: getPrematchFixtures
    intent: List all prematch fixtures for a sport
    question: Which prematch fixtures are scheduled for a sport?
  - id: getPrematchMarkets
    intent: Get full markets for a prematch event
    question: What full markets are available for a prematch event?
  - id: getPrematchLines
    intent: Get compact line view for a prematch event
    question: Can I get just the lines for a prematch event without the full markets?
  phrasing_ops: 5
  slug: pinnodds-com-kit-api
- baseURL: https://pinnodds.com
  baseurl_source: declared
  description: The Ping API from pinnodds-com — 1 operation(s) for ping.
  name: pinnodds-com Ping API
  phrasing_intents:
  - id: getPing
    intent: Check the Pinnacle odds service is up
    question: Is the Pinnacle odds ping endpoint responding?
  phrasing_ops: 1
  slug: pinnodds-com-ping-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/pinnodds-com/capabilities/pinnodds-com-capability-edges.yml
  title: pinnodds-com Business Capability Map
  type: CapabilityMap
  url: capabilities/pinnodds-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pinnodds-com/agentic-access/pinnodds-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pinnodds-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pinnodds-com/rate-limits/pinnodds-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pinnodds-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pinnodds-com/plans/pinnodds-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinnodds-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinnodds-com/rules/pinnodds-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pinnodds-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/pinnodds-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/pinnodds-com/authentication/pinnodds-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinnodds-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pinnodds-com/errors/pinnodds-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pinnodds-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pinnodds-com/conformance/pinnodds-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinnodds-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinnodds-com/llms/pinnodds-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinnodds-com-llms.txt
- group: build
  href: https://artifacts.apis.io/pinnodds-com/mcp/pinnodds-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/pinnodds-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pinnodds-com/mcp/pinnodds-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pinnodds-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pinnodds-com/well-known/pinnodds-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pinnodds-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pinnodds-com/hosts/pinnodds-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinnodds-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinnodds-com/vendors/pinnodds-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinnodds-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/pinnodds-com/packages/pinnodds-com-packages.yml
  title: ''
  type: SDKs
  url: packages/pinnodds-com-packages.yml
- group: build
  href: https://artifacts.apis.io/pinnodds-com/packages/pinnodds-com-packages.yml
  title: ''
  type: Packages
  url: packages/pinnodds-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/pinnodds-com/security/pinnodds-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinnodds-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinnodds.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pinnodds.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pinnodds.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://pinnodds.com/docs
- group: operate
  title: ''
  type: Support
  url: https://t.me/ArbitrageXpro
- group: company
  title: ''
  type: Blog
  url: https://pinnodds.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pinnodds
- group: commercial
  title: ''
  type: Pricing
  url: https://pinnodds.com/pinnacle-api-pricing
- group: start
  title: ''
  type: SignUp
  url: https://pinnodds.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinnodds.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinnodds.com/privacy
- group: commercial
  href: https://artifacts.apis.io/pinnodds-com/terms/pinnodds-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pinnodds-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pinnodds-com/privacy/pinnodds-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pinnodds-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pinnodds-com/eligibility/pinnodds-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pinnodds-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pinnodds-com/data-license/pinnodds-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pinnodds-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://pinnodds.com/openapi.json
  - status: 401
    url: https://pinnodds.com/mcp
  - status: 401
    url: https://t.me/api/mcp
  - status: 200
    url: https://pinnodds.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Pinnodds provides a real-time Pinnacle odds API for developers, delivering live and prematch sports betting market data over WebSocket, Server‑Sent Events, and REST endpoints. The service offers a free trial key with no credit‑card requirement, and paid plans starting at $99/month for higher rate limits and drop‑stream access. Documentation includes quick‑start guides, authentication details, rate‑limit policies, and example client code in Python and Node. The platform also supplies affiliate terms, pricing information, and a Telegram support channel. Pinnodds operates independently of Pinnacle, offering an alternative way to access Pinnacle market data.
finops:
- has_sources: true
  method: derived
  name: pinnodds-com Finops
  primary_unit: subscription
  service_category: ''
  slug: pinnodds-com-finops
  template: false
image: https://pinnodds.com/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pinnodds.com.
  name: pinnodds-com MCP Server
  slug: pinnodds-com-mcp-yml
modified: '2026-10-30'
name: pinnodds-com
nav: Providers
network: true
overview: 'pinnodds-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Drops API, Health API, Kit API, and 1 more. Tagged areas include Company, Sports, Odds, Real-Time, and Pinnacle.


  The pinnodds-com catalog on APIs.io includes 1 Spectral governance ruleset.


  pinnodds-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: pinnodds-com Plans Pricing
  plan_count: 5
  slug: pinnodds-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: pinnodds-com Rate Limits
  slug: pinnodds-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: pinnodds-com API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 3
    warn: 1
  slug: pinnodds-com-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 55.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.5
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 59.8
    discoverability: 81.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pinnodds-com/pinnodds-com-2026-11-03T141230.png
security:
- kind: authentication
  name: pinnodds-com Authentication
  slug: pinnodds-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: pinnodds-com Domain Security
  slug: pinnodds-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: get-events
  slug: pinnodds-com-get-events
  url: https://artifacts.apis.io/pinnodds-com/skills/pinnodds-com-get-events.md
- name: get-events
  slug: pinnodds-com-get_events
  url: https://artifacts.apis.io/pinnodds-com/skills/pinnodds-com-get_events.md
slug: pinnodds-com
tags:
- Company
- Sports
- Odds
- Real-Time
- Pinnacle
website: https://pinnodds.com/
---
