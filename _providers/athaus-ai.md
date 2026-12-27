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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 2
  name: Athaus Agentic Access
  operation_count: 57
  slug: athaus-ai-agentic-access
  summary_line: 57 operations · 29 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: 'Remote MCP server (streamable HTTP) that lets ChatGPT, Claude and other assistants search the Athaus catalog, check a location, set up search agents, decide matches and prepare inquiries and viewings '
  name: Athaus Immobiliensuche MCP Server
  slug: athaus-immobiliensuche-mcp
- description: Anonymous MCP server over the Athaus documentation with tools to list pages, read a page and search the docs.
  name: Athaus Docs MCP Server
  slug: athaus-docs-mcp
- baseURL: https://api.athaus.ai
  baseurl_source: declared
  description: The Public API from Athaus, for public.
  name: Athaus Public API
  slug: athaus-ai-public-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The API Keys API from Athaus, for api keys.
  name: Athaus API Keys API
  slug: athaus-ai-api-keys-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Automations API from Athaus, for automations.
  name: Athaus Automations API
  slug: athaus-ai-automations-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Contacts API from Athaus, for contacts.
  name: Athaus Contacts API
  slug: athaus-ai-contacts-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Events API from Athaus, for events.
  name: Athaus Events API
  slug: athaus-ai-events-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Files API from Athaus, for files.
  name: Athaus Files API
  slug: athaus-ai-files-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Inquiries API from Athaus, for inquiries.
  name: Athaus Inquiries API
  slug: athaus-ai-inquiries-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Listings API from Athaus, for listings.
  name: Athaus Listings API
  slug: athaus-ai-listings-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Me API from Athaus, for me.
  name: Athaus Me API
  slug: athaus-ai-me-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Projects API from Athaus, for projects.
  name: Athaus Projects API
  slug: athaus-ai-projects-api
- baseURL: https://api.athaus.ai/v1
  baseurl_source: declared
  description: The Proposals API from Athaus, for proposals.
  name: Athaus Proposals API
  slug: athaus-ai-proposals-api
- baseURL: https://api.athaus.ai
  baseurl_source: declared
  description: The Test mode API from Athaus, for test mode.
  name: Athaus Test mode API
  slug: athaus-ai-test-mode-api
- baseURL: https://api.athaus.ai
  baseurl_source: declared
  description: The Viewings API from Athaus, for viewings.
  name: Athaus Viewings API
  slug: athaus-ai-viewings-api
- baseURL: https://api.athaus.ai
  baseurl_source: declared
  description: The Webhook Endpoints API from Athaus, for webhook endpoints.
  name: Athaus Webhook Endpoints API
  slug: athaus-ai-webhook-endpoints-api
- baseURL: https://api.athaus.ai
  baseurl_source: declared
  description: The Webhooks API from Athaus, for webhooks.
  name: Athaus Webhooks API
  slug: athaus-ai-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Athaus Ai Webhooks
  slug: athaus-ai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/athaus-ai/agentic-access/athaus-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/athaus-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/athaus-ai/rate-limits/athaus-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/athaus-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/athaus-ai/plans/athaus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/athaus-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/rules/athaus-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/athaus-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/json-ld/athaus-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/athaus-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/athaus-ai/vocabulary/athaus-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/athaus-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/athaus-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/asyncapi/athaus-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/athaus-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/data-model/athaus-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/athaus-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/athaus-ai/changelog/athaus-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/athaus-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/conventions/athaus-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/athaus-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/conventions/athaus-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/athaus-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/athaus-ai/sandbox/athaus-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/athaus-ai-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.athaus.ai/api/v1/fassungen#deprecation
- group: design
  href: https://artifacts.apis.io/athaus-ai/lifecycle/athaus-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/athaus-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/errors/athaus-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/athaus-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/errors/athaus-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/athaus-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/athaus-ai/conformance/athaus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/athaus-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/athaus-ai/llms/athaus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/athaus-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/athaus-ai/mcp/athaus-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/athaus-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/athaus-ai/mcp/athaus-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/athaus-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/athaus-ai/well-known/athaus-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/athaus-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/athaus-ai/hosts/athaus-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/athaus-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/athaus-ai/integrations/athaus-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/athaus-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/athaus-ai/vendors/athaus-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/athaus-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/athaus-ai/authentication/athaus-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/athaus-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/athaus-ai/scopes/athaus-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/athaus-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/athaus-ai/security/athaus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/athaus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.athaus.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.athaus.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.athaus.ai/api/v1/referenz
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.athaus.ai/api/v1
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.athaus.ai/hilfe/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.athaus.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.athaus.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.athaus.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.athaus.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.athaus.ai/neuigkeiten
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.athaus.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.athaus.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.athaus.ai/privacy
created: '2026-12-24'
description: 'Athaus (Athaus AI, also branded Athaus Immobiliensuche) is a German property search operated by Andrual Technologies UG (haftungsbeschränkt) in Berlin: searchers describe the home they want in one sentence and a search agent keeps checking new listings, explains each match and prepares inquiries and viewings that go out only after the person says yes. It publishes an open, keyless catalog API, a key-authenticated /v1 provider API (shared with its provider workspace Lior) with webhooks, idempotency and a test mode, a remote MCP server for ChatGPT and Claude, a docs MCP server and llms.txt.'
image: https://www.athaus.ai/opengraph-image
json_schemas:
- name: Inquiry
  property_count: 15
  slug: athaus-ai-inquiry
- name: ListingPatch
  property_count: 5
  slug: athaus-ai-listing-patch
- name: ListingRequest
  property_count: 5
  slug: athaus-ai-listing-request
- name: ListingResponse
  property_count: 1
  slug: athaus-ai-listing-response
- name: ProjectRequest
  property_count: 3
  slug: athaus-ai-project-request
- name: ProjectResponse
  property_count: 7
  slug: athaus-ai-project-response
jsonld:
- class_count: 59
  name: Athaus Ai Context
  property_count: 130
  slug: athaus-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.athaus.ai over streamable HTTP requiring OAuth; 20 tools listed.
  name: Athaus MCP Server
  slug: ai-athaus-search
modified: '2026-12-24'
name: Athaus
nav: Providers
network: true
overview: 'Athaus publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Public API, API Keys API, Automations API, and 14 more. Tagged areas include Real Estate, Property Search, Germany, MCP, and AI Agents.


  The Athaus catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Athaus'' developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 34 more developer resources.'
plans:
- name: Athaus Plans Pricing
  plan_count: 2
  slug: athaus-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Athaus Rate Limits
  slug: athaus-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Athaus API Rules
  rule_count: 74
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 17
  slug: athaus-ai-rules
scopes:
- name: Athaus Scopes
  scope_count: 3
  slug: athaus-ai-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 64.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Athaus Authentication
  slug: athaus-ai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Athaus Domain Security
  slug: athaus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: athaus-ai-answer-inquiries
  slug: athaus-ai-answer-inquiries
  url: https://artifacts.apis.io/athaus-ai/skills/athaus-ai-answer-inquiries.md
- name: athaus-ai-manage-listings
  slug: athaus-ai-manage-listings
  url: https://artifacts.apis.io/athaus-ai/skills/athaus-ai-manage-listings.md
- name: athaus-ai-receive-webhooks
  slug: athaus-ai-receive-webhooks
  url: https://artifacts.apis.io/athaus-ai/skills/athaus-ai-receive-webhooks.md
- name: athaus-ai-search-catalog
  slug: athaus-ai-search-catalog
  url: https://artifacts.apis.io/athaus-ai/skills/athaus-ai-search-catalog.md
slug: athaus-ai
tags:
- Real Estate
- Property Search
- Germany
- MCP
- AI Agents
- Listings
- Webhook
- Company
website: https://www.athaus.ai/
---
