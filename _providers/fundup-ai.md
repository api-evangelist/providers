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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Fundup AI Agentic Access
  operation_count: 23
  slug: fundup-ai-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) available on every plan. Its tools mirror the REST API: search funding rounds and companies, get a company, its contacts or outreach context, find ICP matches and l'
  name: Fundup AI MCP Server
  slug: fundup-ai-mcp-server
- baseURL: https://fundup.ai
  baseurl_source: declared
  description: The filter vocabulary, usage and limits, and the health check. Free to call.
  name: Fundup AI Account API
  slug: fundup-ai-account-api
- baseURL: https://fundup.ai
  baseurl_source: declared
  description: A company is addressed by its Fundup AI id or by its domain. Every answer about a company counts it once this month, however many endpoints you read it from.
  name: Fundup AI Companies API
  slug: fundup-ai-companies-api
- baseURL: https://fundup.ai
  baseurl_source: declared
  description: Frozen /api/v1, kept byte-compatible
  name: Fundup AI Legacy API
  slug: fundup-ai-legacy-api
- baseURL: https://fundup.ai
  baseurl_source: declared
  description: Funding rounds, acquisitions, hiring signals and ICP matches.
  name: Fundup AI Signals API
  slug: fundup-ai-signals-api
- baseURL: https://fundup.ai
  baseurl_source: declared
  description: Read your webhook endpoints and their deliveries, and send a test. Endpoints are managed in the app.
  name: Fundup AI Webhooks API
  slug: fundup-ai-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Fundup Ai Webhooks
  slug: fundup-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fundup-ai/agentic-access/fundup-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fundup-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fundup-ai/rate-limits/fundup-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fundup-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fundup-ai/plans/fundup-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundup-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fundup-ai/rules/fundup-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fundup-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fundup-ai/json-ld/fundup-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fundup-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fundup-ai/vocabulary/fundup-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fundup-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fundup-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fundup-ai/asyncapi/fundup-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fundup-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fundup-ai/data-model/fundup-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fundup-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/fundup-ai/conventions/fundup-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fundup-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fundup-ai/scopes/fundup-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fundup-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://fundup.ai/docs/legacy
- group: design
  href: https://artifacts.apis.io/fundup-ai/lifecycle/fundup-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fundup-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fundup-ai/errors/fundup-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fundup-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fundup-ai/conformance/fundup-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fundup-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fundup-ai/llms/fundup-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundup-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/fundup-ai/mcp/fundup-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fundup-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fundup-ai/mcp/fundup-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fundup-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fundup-ai/well-known/fundup-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fundup-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/fundup-ai/well-known/fundup-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundup-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fundup-ai/hosts/fundup-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fundup-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/fundup-ai/integrations/fundup-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fundup-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fundup-ai/vendors/fundup-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fundup-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://fundup.ai/security
- group: auth
  href: https://artifacts.apis.io/fundup-ai/authentication/fundup-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fundup-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fundup-ai/security/fundup-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fundup-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fundup-ai/security/fundup-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundup-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fundup.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://fundup.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fundup.ai/docs/fundings
- group: start
  title: ''
  type: GettingStarted
  url: https://fundup.ai/docs/authentication
- group: company
  title: ''
  type: Blog
  url: https://fundup.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fundup.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://fundup.ai/login?next=%2Fdashboard%3Fcta%3Dnav
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundup.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundup.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://fundup.ai/docs/postman-collection.json
- group: operate
  title: ''
  type: Support
  url: https://fundup.ai/contact
- group: company
  title: ''
  type: About
  url: https://fundup.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fundup-ai
- group: other
  title: ''
  type: X
  url: https://x.com/fundupai
created: '2026-12-24'
description: Fundup AI is a daily multi-signal lead feed for B2B sales, business development and recruiting teams, based in Alicante. It tracks newly announced funding rounds, acquisitions, hiring pushes and open leadership roles at companies, matches each company against a customer's Ideal Customer Profile, and supplies decision-maker contacts and outreach context. The data is available in the web app, through a remote MCP server on every plan, and on the Business plan through a REST API and signed outgoing webhooks.
image: https://og.fundup.ai/v1/page/eyJzIjoiWW91ciBsaXZlIGZlZWQgb2YgZnJlc2ggbGVhZHMuIEZ1bmRpbmcsIGhpcmluZyBwdXNoLCBvcGVuIGxlYWRlcnNoaXAgcm9sZXMsIGFjcXVpc2l0aW9uLiBFYWNoIGxlYWQgY29tZXMgd2l0aCBhIGNsZWFyIHJlYXNvbiB0byBhY3QgYW5kIGFuIElDUCBtYXRjaC4gTm8gc2V0dXAsIG5vIG9yY2hlc3RyYXRpb24uIFfigKYiLCJ0IjoiRmluZCBGdW5kZWQgQ29tcGFuaWVzICYgUmVhY2ggVGhlbSBGaXJzdCJ9.5d99550e742069e35e8bbed0be962598.png
json_schemas:
- name: CompanyDetail
  property_count: 24
  slug: fundup-ai-company-detail
- name: Company
  property_count: 14
  slug: fundup-ai-company
- name: IcpMatch
  property_count: 16
  slug: fundup-ai-icp-match
- name: OutreachContext
  property_count: 21
  slug: fundup-ai-outreach-context
- name: SimilarCompany
  property_count: 16
  slug: fundup-ai-similar-company
- name: WebhookEndpoint
  property_count: 14
  slug: fundup-ai-webhook-endpoint
jsonld:
- class_count: 39
  name: Fundup Ai Context
  property_count: 141
  slug: fundup-ai-context
layout: provider
mcp_servers:
- description: 'Fundup AI''s remote MCP server, on every plan. Tools are documented as twins of the API: same code, same fields. Only start_upgrade changes anything, and it only makes a checkout link.'
  name: Fundup AI MCP Server
  slug: fundup-ai-mcp-server
modified: '2026-12-24'
name: Fundup AI
nav: Providers
network: true
overview: 'Fundup AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Companies API, Legacy API, and 3 more. Tagged areas include Company, Funding Data, Sales Intelligence, Lead Generation, and B2B Data.


  The Fundup AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fundup AI''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Fundup AI Plans Pricing
  plan_count: 3
  slug: fundup-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Fundup AI Rate Limits
  slug: fundup-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Fundup AI API Rules
  rule_count: 69
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 6
  slug: fundup-ai-rules
scopes:
- name: Fundup AI Scopes
  scope_count: 1
  slug: fundup-ai-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.39
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fundup AI Authentication
  slug: fundup-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Fundup AI Domain Security
  slug: fundup-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fundup AI Vulnerability Disclosure
  slug: fundup-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: fundup-ai-daily-icp-feed
  slug: fundup-ai-daily-icp-feed
  url: https://artifacts.apis.io/fundup-ai/skills/fundup-ai-daily-icp-feed.md
- name: fundup-ai-find-recent-funding-rounds
  slug: fundup-ai-find-recent-funding-rounds
  url: https://artifacts.apis.io/fundup-ai/skills/fundup-ai-find-recent-funding-rounds.md
- name: fundup-ai-monitor-webhook-deliveries
  slug: fundup-ai-monitor-webhook-deliveries
  url: https://artifacts.apis.io/fundup-ai/skills/fundup-ai-monitor-webhook-deliveries.md
- name: fundup-ai-research-company-for-outreach
  slug: fundup-ai-research-company-for-outreach
  url: https://artifacts.apis.io/fundup-ai/skills/fundup-ai-research-company-for-outreach.md
slug: fundup-ai
tags:
- Company
- Funding Data
- Sales Intelligence
- Lead Generation
- B2B Data
- MCP
- Webhook
- Startups
website: https://fundup.ai/
---
