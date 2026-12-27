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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Syncly Agentic Access
  operation_count: 4
  slug: syncly-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://mcp.syncly.app
  baseurl_source: declared
  description: The Health API from Syncly — 1 operation(s) for health.
  name: Syncly Health API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the server health
    question: Is the Syncly server up and responding?
  phrasing_ops: 1
  slug: syncly-health-api
- baseURL: https://mcp.syncly.app
  baseurl_source: declared
  description: The .well Known API from Syncly — 3 operation(s) for .well known.
  name: Syncly .well Known API
  phrasing_intents:
  - id: oauth_protected_resource__well_known_oauth_protected_resource_mcp_get
    intent: Get the MCP OAuth protected resource URL
    question: Where is the MCP server's OAuth protected resource URL?
  - id: oauth_protected_resource__well_known_oauth_protected_resource_get
    intent: Get the well-known OAuth protected resource URL
    question: Where is the well-known OAuth protected resource URL?
  - id: openai_apps_challenge__well_known_openai_apps_challenge_get
    intent: Get the OpenAI Apps Challenge URL
    question: Where is the OpenAI Apps Challenge well-known URL?
  phrasing_ops: 3
  slug: syncly-well-known-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/syncly/agentic-access/syncly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/syncly-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://syncly.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://syncly-a76215af.mintlify.app/en
- group: docs
  title: ''
  type: Documentation
  url: https://syncly-a76215af.mintlify.app/en
- group: start
  title: ''
  type: GettingStarted
  url: https://syncly-a76215af.mintlify.app/en/quick-start/getting-started
- group: company
  title: ''
  type: Blog
  url: https://syncly.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://syncly.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://creator.syncly.app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syncly.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syncly.app/privacy
- group: agent
  href: https://artifacts.apis.io/syncly/mcp/syncly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/syncly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/syncly/llms/syncly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syncly-llms.txt
- group: auth
  href: https://artifacts.apis.io/syncly/authentication/syncly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syncly-authentication.yml
- group: design
  href: https://artifacts.apis.io/syncly/conformance/syncly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syncly-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://syncly.app/security
- group: auth
  href: https://artifacts.apis.io/syncly/security/syncly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syncly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/syncly/security/syncly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/syncly-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://syncly.app/security
- group: docs
  href: https://artifacts.apis.io/syncly/openapi/_original/syncly-social-mcp-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/syncly-social-mcp-openapi.json
- group: build
  href: https://artifacts.apis.io/syncly/mcp/syncly-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/syncly-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/syncly/well-known/syncly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syncly-well-known.yml
- group: auth
  href: https://artifacts.apis.io/syncly/scopes/syncly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/syncly-scopes.yml
- group: design
  href: https://artifacts.apis.io/syncly/conventions/syncly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/syncly-conventions.yml
- group: design
  href: https://artifacts.apis.io/syncly/errors/syncly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/syncly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/syncly/lifecycle/syncly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/syncly-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/syncly/plans/syncly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syncly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/syncly/rate-limits/syncly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/syncly-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/syncly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/syncly/overlays/syncly-social-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/syncly-social-mcp-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/syncly/terms/syncly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syncly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syncly/privacy/syncly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syncly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/syncly/compliance/syncly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/syncly-compliance.yml
- group: other
  href: https://artifacts.apis.io/syncly/eligibility/syncly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/syncly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/syncly/data-license/syncly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/syncly-data-license.yml
created: '2026-07-17'
description: Syncly is an AI-native social and customer intelligence platform (backed by Y Combinator, SoftBank, 500 Global, and Rebel) that unifies customer feedback and social conversations into a single source of truth. It aggregates feedback from tickets, chat, email, surveys, reviews, and social, then uses AI to auto-tag, cluster, and sentiment-score every message into the themes that matter. Its social intelligence surface listens across TikTok, Reels, and Shorts with speech-to-text and vision AI for competitive analysis, creator discovery, and campaign measurement, while "Hey Syncly" lets teams query their data in plain language. Syncly exposes its data to AI assistants through a hosted remote MCP connector (Claude, ChatGPT, Cursor, and more) rather than a public REST API.
finops:
- has_sources: true
  method: derived
  name: Syncly Finops
  primary_unit: subscription
  service_category: ''
  slug: syncly-finops
  template: false
image: https://framerusercontent.com/images/eVsReqyksUv6paQaME2J7epX8.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.syncly.app over HTTP.
  name: Syncly Social MCP Server
  slug: syncly-social-mcp-server
modified: '2026-09-16'
name: Syncly
nav: Providers
network: true
overview: 'Syncly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Health API and .well Known API. Tagged areas include Company, Social Intelligence, Social Listening, Customer Feedback, and Voice of Customer.


  The Syncly catalog on APIs.io includes 1 Spectral governance ruleset.


  Syncly''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, authentication, and 28 more developer resources.'
plans:
- name: Syncly Plans Pricing
  plan_count: 3
  slug: syncly-plans-pricing
- name: Syncly Price Estimates
  plan_count: 0
  slug: syncly-price-estimates
random_paper: 34
rate_limits:
- limit_count: 0
  name: Syncly Rate Limits
  slug: syncly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Syncly API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: syncly-rules
scopes:
- name: Syncly Scopes
  scope_count: 2
  slug: syncly-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.84
      facet: regulatory
      mean: 15.1
      score: 40.7
      weight: 0.15
    base: 48.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.17
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 43.0
    developer_ergonomics: 45.9
    discoverability: 71.7
    operational_transparency: 9.5
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/syncly/syncly-2026-08-17T082226.png
security:
- kind: authentication
  name: Syncly Authentication
  slug: syncly-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Syncly Domain Security
  slug: syncly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Syncly Vulnerability Disclosure
  slug: syncly-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: Connect to the Syncly Social MCP server
  slug: syncly-connect-social-mcp
  url: https://artifacts.apis.io/syncly/skills/syncly-connect-social-mcp.md
slug: syncly
tags:
- Company
- Social Intelligence
- Social Listening
- Customer Feedback
- Voice of Customer
- Creator Marketing
- Analytics
- Artificial Intelligence
- MCP
website: https://syncly.app
---
