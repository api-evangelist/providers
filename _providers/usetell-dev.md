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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://usetell.dev/api/v1
  baseurl_source: declared
  description: 'REST over HTTPS with JSON bodies, authenticated with an Authorization: Bearer tell_live_ key created in the app. Enrich one lead synchronously, start and pause list runs, read leads and their dossiers'
  name: Tell REST API
  slug: tell-rest-api
- description: Remote Streamable HTTP MCP server, protected by OAuth 2.1 (authorization code with PKCE, dynamic client registration), giving Claude and other MCP clients tools to enrich leads, run lists, search lead
  name: Tell MCP Server
  slug: tell-mcp-server
artifact_total: 19
asyncapis:
- description: ''
  name: Usetell Dev Webhooks
  slug: usetell-dev-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/usetell-dev/rate-limits/usetell-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usetell-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usetell-dev/plans/usetell-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usetell-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usetell-dev/rules/usetell-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/usetell-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/usetell-dev/json-ld/usetell-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usetell-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/usetell-dev/vocabulary/usetell-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usetell-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usetell-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usetell-dev/asyncapi/usetell-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usetell-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/usetell-dev/data-model/usetell-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usetell-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/usetell-dev/conventions/usetell-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usetell-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/usetell-dev/authentication/usetell-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usetell-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usetell-dev/scopes/usetell-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usetell-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/usetell-dev/lifecycle/usetell-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usetell-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usetell-dev/errors/usetell-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usetell-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usetell-dev/conformance/usetell-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usetell-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usetell-dev/llms/usetell-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usetell-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/usetell-dev/mcp/usetell-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/usetell-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usetell-dev/mcp/usetell-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usetell-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usetell-dev/well-known/usetell-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usetell-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/usetell-dev/hosts/usetell-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/usetell-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/usetell-dev/integrations/usetell-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/usetell-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/usetell-dev/vendors/usetell-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/usetell-dev-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://usetell.dev/glossary/webhook
- group: company
  title: ''
  type: Website
  url: https://usetell.dev/
- group: auth
  href: https://artifacts.apis.io/usetell-dev/security/usetell-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usetell-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://usetell.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://usetell.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://usetell.dev/guides/lead-enrichment-api
- group: commercial
  title: ''
  type: Pricing
  url: https://usetell.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://usetell.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usetell.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usetell.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usetell
- group: build
  title: ''
  type: Integrations
  url: https://usetell.dev/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://usetell.dev/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://usetell.dev/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://usetell.dev/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://usetell.dev/pricing
created: '2026-12-24'
description: 'Tell, operated by Fackt Labs LLC, is an agentic outreach service: from a name and a company domain it finds the right person, verifies a work email through a waterfall of licensed providers (Hunter and FullEnrich), reads the company''s public pages for what it sells and fresh buying signals (hiring, funding, launches, pricing changes, App Store rating drops), writes a first line and sends sequences from the user''s own inbox. It exposes a bearer-key REST API under usetell.dev/api/v1, signed lead.found and signal.fired webhooks, and a remote OAuth-protected MCP server at usetell.dev/mcp listed in the official MCP Registry.'
image: https://usetell.dev/og.png?v=3
json_schemas:
- name: GetApiV1LeadsIdResponse
  property_count: 4
  slug: usetell-dev-get-api-v1-leads-id-response
- name: GetApiV1MeResponse
  property_count: 2
  slug: usetell-dev-get-api-v1-me-response
- name: GetApiV1RunsIdResponse
  property_count: 3
  slug: usetell-dev-get-api-v1-runs-id-response
- name: PostApiV1EnrichResponse
  property_count: 4
  slug: usetell-dev-post-api-v1-enrich-response
- name: PostApiV1RunsRequest
  property_count: 2
  slug: usetell-dev-post-api-v1-runs-request
- name: PostApiV1SignalsIdRequest
  property_count: 1
  slug: usetell-dev-post-api-v1-signals-id-request
jsonld:
- class_count: 13
  name: Usetell Dev Context
  property_count: 16
  slug: usetell-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at usetell.dev over streamable HTTP requiring OAuth; 13 tools listed.
  name: Tell
  slug: tell
modified: '2026-12-24'
name: Tell
nav: Providers
network: true
overview: 'Tell is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Lead Enrichment, Email Verification, Sales, and Cold Email.


  The Tell catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tell''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Tell Plans Pricing
  plan_count: 4
  slug: usetell-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 8
  name: Tell Rate Limits
  slug: usetell-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Tell API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: usetell-dev-rules
scopes:
- name: Tell Scopes
  scope_count: 1
  slug: usetell-dev-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.48
      facet: regulatory
      mean: 15.1
      score: 45.0
      weight: 0.15
    base: 44.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.04
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tell Authentication
  slug: usetell-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tell Domain Security
  slug: usetell-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: enrich-a-lead
  slug: usetell-dev-enrich-a-lead
  url: https://artifacts.apis.io/usetell-dev/skills/usetell-dev-enrich-a-lead.md
- name: enrich-a-list-and-watch-signals
  slug: usetell-dev-enrich-a-list-and-watch-signals
  url: https://artifacts.apis.io/usetell-dev/skills/usetell-dev-enrich-a-list-and-watch-signals.md
slug: usetell-dev
tags:
- Company
- Lead Enrichment
- Email Verification
- Sales
- Cold Email
- Buying Signals
- MCP
- Outreach
website: https://usetell.dev/
---
