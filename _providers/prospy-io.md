---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Prospy Agentic Access
  operation_count: 41
  slug: prospy-io-agentic-access
  summary_line: 41 operations · 27 acting
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) exposing the REST API operations as tools under the same names, plus agent-only tools for reply opportunities, daily briefs, thread dossiers, leads, brand voice bri
  name: Prospy MCP Server
  slug: prospy-mcp-server
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Alerts API from Prospy, for alerts.
  name: Prospy Alerts API
  slug: prospy-io-alerts-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Categories API from Prospy, for categories.
  name: Prospy Categories API
  slug: prospy-io-categories-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Keyword Groups API from Prospy, for keyword groups.
  name: Prospy Keyword Groups API
  slug: prospy-io-keyword-groups-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Keywords API from Prospy, for keywords.
  name: Prospy Keywords API
  slug: prospy-io-keywords-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Me API from Prospy, for me.
  name: Prospy Me API
  slug: prospy-io-me-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Mentions API from Prospy, for mentions.
  name: Prospy Mentions API
  slug: prospy-io-mentions-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Projects API from Prospy, for projects.
  name: Prospy Projects API
  slug: prospy-io-projects-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Saved Views API from Prospy, for saved views.
  name: Prospy Saved Views API
  slug: prospy-io-saved-views-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Webhook Deliveries API from Prospy, for webhook deliveries.
  name: Prospy Webhook Deliveries API
  slug: prospy-io-webhook-deliveries-api
- baseURL: https://prospy.io/api/v1
  baseurl_source: declared
  description: The Webhooks API from Prospy, for webhooks.
  name: Prospy Webhooks API
  slug: prospy-io-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Prospy Io Webhooks
  slug: prospy-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/prospy-io/agentic-access/prospy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prospy-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/prospy-io/rate-limits/prospy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prospy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prospy-io/plans/prospy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prospy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prospy-io/rules/prospy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/prospy-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/prospy-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prospy-io/asyncapi/prospy-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prospy-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prospy-io/conventions/prospy-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prospy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/prospy-io/conventions/prospy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prospy-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/prospy-io/scopes/prospy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/prospy-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/prospy-io/lifecycle/prospy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prospy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prospy-io/errors/prospy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prospy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prospy-io/conformance/prospy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prospy-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/prospy-io/overlays/prospy-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prospy-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/prospy-io/llms/prospy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prospy-io-llms.txt
- group: build
  href: https://artifacts.apis.io/prospy-io/mcp/prospy-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/prospy-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/prospy-io/mcp/prospy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prospy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prospy-io/well-known/prospy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prospy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/prospy-io/hosts/prospy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prospy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/prospy-io/integrations/prospy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prospy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prospy-io/vendors/prospy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prospy-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://prospy.io/integrations/webhooks
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://prospy.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://prospy.io/privacy
- group: company
  title: ''
  type: Website
  url: https://prospy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://prospy.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://prospy.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://prospy.io/docs/start-here
- group: company
  title: ''
  type: Blog
  url: https://prospy.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://prospy.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://prospy.io/auth?mode=signup
- group: start
  title: ''
  type: Login
  url: https://prospy.io/auth?next=%2Fhome
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prospy.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prospy.io/terms
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/fdarkaou/prospy-mcp
- group: auth
  href: https://artifacts.apis.io/prospy-io/authentication/prospy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prospy-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prospy-io/security/prospy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prospy-io-domain-security.yml
created: '2026-12-25'
description: Prospy is a social listening and lead-finding product run by FD Digital. It watches X, Reddit, Hacker News, Bluesky, YouTube, LinkedIn, Threads, TikTok, Quora, Product Hunt, GitHub and Medium for a project's keywords, scores every matching post with AI for relevance and buying intent, surfaces threads that rank on Google and gaps in AI-search citations, and delivers results to email, Slack, Discord, signed webhooks, a REST API described by OpenAPI 3.1 and a remote MCP server for AI agents.
image: https://prospy.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at prospy.io over streamable HTTP requiring OAuth; 50 tools listed.
  name: Prospy MCP Server
  slug: prospy-mcp-server
modified: '2026-12-25'
name: Prospy
nav: Providers
network: true
overview: 'Prospy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Alerts API, Categories API, Keyword Groups API, and 8 more. Tagged areas include Social Listening, Lead Generation, Brand Monitoring, AI Search Visibility, and Reddit.


  The Prospy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Prospy''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 29 more developer resources.'
plans:
- name: Prospy Plans Pricing
  plan_count: 3
  slug: prospy-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Prospy Rate Limits
  slug: prospy-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Prospy API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: prospy-io-rules
scopes:
- name: Prospy Scopes
  scope_count: 2
  slug: prospy-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 15.1
      score: 35.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.81
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 61.7
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Prospy Authentication
  slug: prospy-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Prospy Domain Security
  slug: prospy-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: prospy-social-listening
  slug: prospy-io-social-listening
  url: https://artifacts.apis.io/prospy-io/skills/prospy-io-social-listening.md
- name: prospy-triage-mentions
  slug: prospy-io-triage-mentions
  url: https://artifacts.apis.io/prospy-io/skills/prospy-io-triage-mentions.md
- name: prospy-webhook-integration
  slug: prospy-io-webhook-integration
  url: https://artifacts.apis.io/prospy-io/skills/prospy-io-webhook-integration.md
slug: prospy-io
tags:
- Social Listening
- Lead Generation
- Brand Monitoring
- AI Search Visibility
- Reddit
- MCP
- Webhook
- Marketing
website: https://prospy.io/
---
