---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Mentions.dev Agentic Access
  operation_count: 57
  slug: mentions-dev-agentic-access
  summary_line: 57 operations · 23 acting
api_count: 1
apis:
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The account API from Mentions.dev, for account.
  name: Mentions.dev Account API
  slug: mentions-dev-account-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The Agent sign-up API from Mentions.dev, for agent sign-up.
  name: Mentions.dev Agent sign-up API
  slug: mentions-dev-agent-sign-up-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The analytics API from Mentions.dev, for analytics.
  name: Mentions.dev Analytics API
  slug: mentions-dev-analytics-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The answers API from Mentions.dev, for answers.
  name: Mentions.dev Answers API
  slug: mentions-dev-answers-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The brands API from Mentions.dev, for brands.
  name: Mentions.dev Brands API
  slug: mentions-dev-brands-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The events API from Mentions.dev, for events.
  name: Mentions.dev Events API
  slug: mentions-dev-events-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The mentions API from Mentions.dev, for mentions.
  name: Mentions.dev Mentions API
  slug: mentions-dev-mentions-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The monitors API from Mentions.dev, for monitors.
  name: Mentions.dev Monitors API
  slug: mentions-dev-monitors-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The reviews API from Mentions.dev, for reviews.
  name: Mentions.dev Reviews API
  slug: mentions-dev-reviews-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The rules API from Mentions.dev, for rules.
  name: Mentions.dev Rules API
  slug: mentions-dev-rules-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The search API from Mentions.dev, for search.
  name: Mentions.dev Search API
  slug: mentions-dev-search-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The social API from Mentions.dev, for social.
  name: Mentions.dev Social API
  slug: mentions-dev-social-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The views API from Mentions.dev, for views.
  name: Mentions.dev Views API
  slug: mentions-dev-views-api
- baseURL: https://api.mentions.dev/v1
  baseurl_source: declared
  description: The webhooks API from Mentions.dev, for webhooks.
  name: Mentions.dev Webhooks API
  slug: mentions-dev-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Mentions Dev Webhooks
  slug: mentions-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/mentions-dev/agentic-access/mentions-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mentions-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mentions-dev/rate-limits/mentions-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mentions-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mentions-dev/plans/mentions-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mentions-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mentions-dev/rules/mentions-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/mentions-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/mentions-dev/json-ld/mentions-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mentions-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/mentions-dev/vocabulary/mentions-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mentions-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mentions-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mentions-dev/asyncapi/mentions-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mentions-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mentions-dev/data-model/mentions-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mentions-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mentions-dev/changelog/mentions-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mentions-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/mentions-dev/conventions/mentions-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mentions-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/mentions-dev/conventions/mentions-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mentions-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/mentions-dev/sandbox/mentions-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mentions-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/mentions-dev/security/mentions-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mentions-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mentions-dev/authentication/mentions-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mentions-dev-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://mentions.dev/docs/versioning
- group: design
  href: https://artifacts.apis.io/mentions-dev/lifecycle/mentions-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mentions-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mentions-dev/errors/mentions-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mentions-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mentions-dev/conformance/mentions-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mentions-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/mentions-dev/overlays/mentions-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mentions-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mentions-dev/llms/mentions-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentions-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/mentions-dev/mcp/mentions-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mentions-dev-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/mentions-dev/well-known/mentions-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mentions-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/mentions-dev/well-known/mentions-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mentions-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/mentions-dev/well-known/mentions-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mentions-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mentions-dev/hosts/mentions-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mentions-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentions-dev/vendors/mentions-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mentions-dev-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://mentions.dev/platforms/news
- group: company
  title: ''
  type: Website
  url: https://mentions.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mentions.dev/solutions/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mentions.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mentions.dev/docs/brands
- group: auth
  title: ''
  type: Authentication
  url: https://mentions.dev/docs/authentication
- group: start
  title: ''
  type: Sandbox
  url: https://mentions.dev/docs/testing
- group: design
  title: ''
  type: Errors
  url: https://mentions.dev/docs/errors
- group: agent
  title: ''
  type: MCPServer
  url: https://mentions.dev/mcp-server
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mentions.dev/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://mentions.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://mentions.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://mentions.dev/blog
- group: company
  title: ''
  type: About
  url: https://mentions.dev/about
- group: operate
  title: ''
  type: Support
  url: https://mentions.dev/contact
- group: start
  title: ''
  type: SignUp
  url: https://mentions.dev/auth/signup
- group: start
  title: ''
  type: Login
  url: https://mentions.dev/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentions.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentions.dev/privacy
- group: auth
  href: https://artifacts.apis.io/mentions-dev/security/mentions-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mentions-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mentions-dev/security/mentions-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentions-dev-domain-security.yml
created: '2026-12-24'
description: Mentions.dev, operated by Mentions, LLC, is an AEO (answer engine optimization) and brand monitoring API for developers and AI agents. It shows how AI assistants such as ChatGPT, Gemini, Claude and Perplexity answer questions about a brand and which pages they cite, and tracks brand mentions across social platforms, developer communities, app stores, review sites and organic search, available through a REST API with bearer-key authentication and a hosted MCP server.
image: https://mentions.dev/opengraph-image
jsonld:
- class_count: 2
  name: Mentions Dev Context
  property_count: 6
  slug: mentions-dev-context
layout: provider
mcp_servers:
- description: ''
  name: Mentions.dev MCP Server
  slug: mcp-server
modified: '2026-12-24'
name: Mentions.dev
nav: Providers
network: true
overview: 'Mentions.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Agent sign-up API, Analytics API, and 11 more. Tagged areas include Company, Brand Monitoring, AI Visibility, Answer Engine Optimization, and Social Listening.


  The Mentions.dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mentions.dev''s developer surface includes changelog, sandbox, authentication, documentation, API reference, pricing, engineering blog, and 41 more developer resources.'
plans:
- name: Mentions.dev Plans Pricing
  plan_count: 2
  slug: mentions-dev-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Mentions.dev Rate Limits
  slug: mentions-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Mentions.dev API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 7
  slug: mentions-dev-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 69.7
    developer_ergonomics: 52.9
    discoverability: 86.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mentions.dev Authentication
  slug: mentions-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Mentions.dev Domain Security
  slug: mentions-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mentions.dev Vulnerability Disclosure
  slug: mentions-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: mentions-dev-check-ai-visibility
  slug: mentions-dev-check-ai-visibility
  url: https://artifacts.apis.io/mentions-dev/skills/mentions-dev-check-ai-visibility.md
- name: mentions
  slug: mentions-dev-provider-skill
  url: https://artifacts.apis.io/mentions-dev/skills/mentions-dev-provider-skill.md
- name: mentions-dev-set-up-a-monitor
  slug: mentions-dev-set-up-a-monitor
  url: https://artifacts.apis.io/mentions-dev/skills/mentions-dev-set-up-a-monitor.md
- name: mentions-dev-triage-mentions
  slug: mentions-dev-triage-mentions
  url: https://artifacts.apis.io/mentions-dev/skills/mentions-dev-triage-mentions.md
- name: mentions-dev-webhook-notifications
  slug: mentions-dev-webhook-notifications
  url: https://artifacts.apis.io/mentions-dev/skills/mentions-dev-webhook-notifications.md
slug: mentions-dev
tags:
- Company
- Brand Monitoring
- AI Visibility
- Answer Engine Optimization
- Social Listening
- Reviews
- Search
- MCP
- AI Agents
website: https://mentions.dev/
---
