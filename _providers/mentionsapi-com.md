---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: MentionsAPI Agentic Access
  operation_count: 28
  slug: mentionsapi-com-agentic-access
  summary_line: 28 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Legacy multi-provider LLM queries. Still mounted; new integrations should use Check.
  name: MentionsAPI Ask API
  slug: mentionsapi-com-ask-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Stripe Checkout and Customer Portal. Session JWT. Monthly is $5 for 1,000 credits; annual is $54 for 12,000 credits.
  name: MentionsAPI Billing API
  slug: mentionsapi-com-billing-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Brand mention checks across AI search surfaces. Primary endpoint.
  name: MentionsAPI Check API
  slug: mentionsapi-com-check-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Head-to-head delta between two brands or two queries.
  name: MentionsAPI Compare API
  slug: mentionsapi-com-compare-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Query discovery ranked by AI search volume.
  name: MentionsAPI Discover API
  slug: mentionsapi-com-discover-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Standalone brand-mention extraction from arbitrary text.
  name: MentionsAPI Extract Brands API
  slug: mentionsapi-com-extract-brands-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Public per-platform reliability snapshot. No auth.
  name: MentionsAPI Health API
  slug: mentionsapi-com-health-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: API key management. Authenticated with a Supabase session JWT, not an API key.
  name: MentionsAPI Keys API
  slug: mentionsapi-com-keys-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Query and crawl the LLM brand-mentions database.
  name: MentionsAPI Mentions API
  slug: mentionsapi-com-mentions-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Dashboard monitor CRUD. Session JWT. V2 scaffold; execution runs on the Worker cron.
  name: MentionsAPI Monitors API
  slug: mentionsapi-com-monitors-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Historical usage reporting for the calling account.
  name: MentionsAPI Usage API
  slug: mentionsapi-com-usage-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Scheduled brand-rank watches with webhook delivery.
  name: MentionsAPI Watch API
  slug: mentionsapi-com-watch-api
- baseURL: https://api.mentionsapi.com
  baseurl_source: declared
  description: Outbound webhook endpoint management. Session JWT.
  name: MentionsAPI Webhooks API
  slug: mentionsapi-com-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Mentionsapi Com Webhooks
  slug: mentionsapi-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mentionsapi-com/capabilities/mentionsapi-com-capability-edges.yml
  title: MentionsAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/mentionsapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mentionsapi-com/agentic-access/mentionsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mentionsapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mentionsapi-com/rate-limits/mentionsapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mentionsapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mentionsapi-com/plans/mentionsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mentionsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mentionsapi-com/rules/mentionsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mentionsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mentionsapi-com/json-ld/mentionsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mentionsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mentionsapi-com/vocabulary/mentionsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mentionsapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mentionsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mentionsapi-com/asyncapi/mentionsapi-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mentionsapi-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mentionsapi-com/data-model/mentionsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mentionsapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mentionsapi-com/changelog/mentionsapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mentionsapi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mentionsapi-com/authentication/mentionsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mentionsapi-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/mentionsapi-com/lifecycle/mentionsapi-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mentionsapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mentionsapi-com/lifecycle/mentionsapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mentionsapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mentionsapi-com/errors/mentionsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mentionsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mentionsapi-com/conformance/mentionsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mentionsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mentionsapi-com/llms/mentionsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentionsapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mentionsapi-com/mcp/mentionsapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mentionsapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mentionsapi-com/well-known/mentionsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mentionsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mentionsapi-com/hosts/mentionsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mentionsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentionsapi-com/vendors/mentionsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mentionsapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentionsapi.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://mentionsapi.com/status
- group: auth
  title: ''
  type: Security
  url: https://mentionsapi.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentionsapi.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://mentionsapi.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://mentionsapi.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/mentionsapi-com/security/mentionsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentionsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentionsapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://mentionsapi.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://mentionsapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://mentionsapi.com/blog
created: '2026-12-02'
description: MentionsAPI provides a unified API that enables developers to monitor and retrieve brand mentions across major AI search platforms such as ChatGPT, Claude, Gemini, and Perplexity. The service offers credit‑based pricing, a free tier of 300 credits on signup, and MCP‑native integration, helping teams track AI‑driven brand visibility and optimize answer‑engine performance.
image: https://mentionsapi.com/opengraph-image?f9c173dcf8a02e98
json_schemas:
- name: AskRequest
  property_count: 14
  slug: mentionsapi-com-ask-request
- name: CheckResponse
  property_count: 12
  slug: mentionsapi-com-check-response
- name: CompareResponse
  property_count: 7
  slug: mentionsapi-com-compare-response
- name: HealthResponse
  property_count: 5
  slug: mentionsapi-com-health-response
- name: MentionsCrawlResponse
  property_count: 8
  slug: mentionsapi-com-mentions-crawl-response
- name: WatchRequest
  property_count: 7
  slug: mentionsapi-com-watch-request
jsonld:
- class_count: 79
  name: Mentionsapi Com Context
  property_count: 166
  slug: mentionsapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.mentionsapi.com requiring OAuth.
  name: MentionsAPI MCP Server
  slug: mentionsapi-com-mcp-yml
modified: '2026-12-02'
name: MentionsAPI
nav: Providers
network: true
overview: 'MentionsAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Ask API, Billing API, Check API, and 10 more. Tagged areas include Company, Artificial Intelligence, Brand Monitoring, Search Visibility, and Developer Tools.


  The MentionsAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MentionsAPI''s developer surface includes changelog, authentication, API reference, documentation, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: MentionsAPI Plans Pricing
  plan_count: 3
  slug: mentionsapi-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: MentionsAPI Rate Limits
  slug: mentionsapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: MentionsAPI API Rules
  rule_count: 72
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 11
  slug: mentionsapi-com-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.59
  coverage:
    artifact_dirs: 29
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.5
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 81.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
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
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mentionsapi-com/mentionsapi-com-2026-12-08T230745.png
security:
- kind: authentication
  name: MentionsAPI Authentication
  slug: mentionsapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MentionsAPI Domain Security
  slug: mentionsapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: mentionsapi-com-create-ask
  slug: mentionsapi-com-create-ask
  url: https://artifacts.apis.io/mentionsapi-com/skills/mentionsapi-com-create-ask.md
- name: mentionsapi-com-create-monitor
  slug: mentionsapi-com-create-monitor
  url: https://artifacts.apis.io/mentionsapi-com/skills/mentionsapi-com-create-monitor.md
- name: mentionsapi-com-manage-webhooks
  slug: mentionsapi-com-manage-webhooks
  url: https://artifacts.apis.io/mentionsapi-com/skills/mentionsapi-com-manage-webhooks.md
- name: mentionsapi-com-trigger-crawl-and-search
  slug: mentionsapi-com-trigger-crawl-and-search
  url: https://artifacts.apis.io/mentionsapi-com/skills/mentionsapi-com-trigger-crawl-and-search.md
slug: mentionsapi-com
tags:
- Company
- Artificial Intelligence
- Brand Monitoring
- Search Visibility
- Developer Tools
website: https://mentionsapi.com
---
