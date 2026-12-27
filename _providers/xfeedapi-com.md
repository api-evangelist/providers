---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: XFeedAPI Agentic Access
  operation_count: 75
  slug: xfeedapi-com-agentic-access
  summary_line: 75 operations
api_count: 1
apis:
- baseURL: https://api.xfeedapi.com
  baseurl_source: declared
  description: Read-only REST API for public X posts, user profiles, timelines, advanced search, replies, followers, lists, communities, trends and Spaces, authenticated with an xf_ API key (Bearer or X-API-Key).
  name: XFeedAPI REST API
  slug: xfeedapi-rest-api
- description: Hosted Streamable HTTP MCP server exposing read-only X tools (profiles, timelines, search, batch tweets, replies, followers, trends, list tweets) to AI agents.
  name: XFeedAPI Hosted MCP
  slug: xfeedapi-hosted-mcp
artifact_total: 13
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.xfeedapi.com&
- group: agent
  href: https://artifacts.apis.io/xfeedapi-com/agentic-access/xfeedapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xfeedapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/xfeedapi-com/rate-limits/xfeedapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xfeedapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xfeedapi-com/plans/xfeedapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xfeedapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xfeedapi-com/rules/xfeedapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xfeedapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xfeedapi-com/json-ld/xfeedapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xfeedapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xfeedapi-com/vocabulary/xfeedapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xfeedapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xfeedapi-com/data-model/xfeedapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xfeedapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/xfeedapi-com/conventions/xfeedapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xfeedapi-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/xfeedapi-com/sandbox/xfeedapi-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xfeedapi-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://xfeedapi.com/about
- group: design
  href: https://artifacts.apis.io/xfeedapi-com/lifecycle/xfeedapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xfeedapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xfeedapi-com/errors/xfeedapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xfeedapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xfeedapi-com/conformance/xfeedapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xfeedapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xfeedapi-com/llms/xfeedapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xfeedapi-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/xfeedapi-com/well-known/xfeedapi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xfeedapi-com-security.txt
- group: auth
  href: https://artifacts.apis.io/xfeedapi-com/well-known/xfeedapi-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xfeedapi-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/xfeedapi-com/well-known/xfeedapi-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xfeedapi-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/xfeedapi-com/well-known/xfeedapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xfeedapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xfeedapi-com/hosts/xfeedapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xfeedapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xfeedapi-com/vendors/xfeedapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xfeedapi-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.x.com/x-api/getting-started/pricing
- group: auth
  href: https://artifacts.apis.io/xfeedapi-com/authentication/xfeedapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xfeedapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xfeedapi-com/security/xfeedapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xfeedapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xfeedapi-com/security/xfeedapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xfeedapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xfeedapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://xfeedapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://xfeedapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://xfeedapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://xfeedapi.com/sign-up?redirect=%2Fdashboard
- group: start
  title: ''
  type: Login
  url: https://xfeedapi.com/sign-in?redirect=%2Fdashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xfeedapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xfeedapi.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://xfeedapi.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jiangqizheng
- group: other
  title: ''
  type: APICatalog
  url: https://xfeedapi.com/.well-known/api-catalog
- group: operate
  title: ''
  type: Support
  url: https://xfeedapi.com/about
created: '2026-12-16'
description: XFeedAPI is an independent, read-only data API for public X (Twitter) posts, profiles, timelines, advanced search, replies, followers, lists, communities, trends and Spaces, with a twitterapi.io-compatible /twitter route set and a /v1 route set. It is sold as non-expiring prepaid PAYG credit packs with a 14-day free trial and optional accountless x402 Base USDC pay-per-request, and ships a hosted Streamable HTTP MCP server for AI agents.
image: https://xfeedapi.com/og-en.png
json_schemas:
- name: PaginatedEnvelopeFields
  property_count: 6
  slug: xfeedapi-com-paginated-envelope-fields
- name: TweetsBatchResponse
  property_count: 4
  slug: xfeedapi-com-tweets-batch-response
jsonld:
- class_count: 4
  name: Xfeedapi Com Context
  property_count: 13
  slug: xfeedapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.xfeedapi.com requiring an API key; 8 tools listed.
  name: XFeedAPI Hosted MCP
  slug: xfeedapi-hosted-mcp
modified: '2026-12-21'
name: XFeedAPI
nav: Providers
network: true
overview: 'XFeedAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API, and 1 more. Tagged areas include Company, Social Media, X, Twitter, and Data.


  The XFeedAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XFeedAPI''s developer surface includes sandbox, getting-started guide, authentication, documentation, API reference, pricing, signup flow, and 30 more developer resources.'
plans:
- name: XFeedAPI Plans Pricing
  plan_count: 7
  slug: xfeedapi-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 12
  name: XFeedAPI Rate Limits
  slug: xfeedapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: XFeedAPI API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: xfeedapi-com-rules
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 63.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.54
  coverage:
    artifact_dirs: 24
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: XFeedAPI Authentication
  slug: xfeedapi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: XFeedAPI Domain Security
  slug: xfeedapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: XFeedAPI Vulnerability Disclosure
  slug: xfeedapi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xfeedapi-com
tags:
- Company
- Social Media
- X
- Twitter
- Data
- MCP
- Search
- Read Only
website: https://xfeedapi.com/
---
