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
    error_semantics: false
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
    pagination_ratio: paginated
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
  score: 46.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://my.leadcapture.io/api
  baseurl_source: declared
  description: Pull-based Enterprise API for syncing lead records into a data warehouse (Snowflake, BigQuery, Redshift, Databricks). Clients page through leads with a cursor (since / next_cursor), optionally filtere
  name: LeadCapture Data API
  slug: leadcapture-data-api
- description: 'Remote streamable-HTTP Model Context Protocol server (Agent Access, beta) that gives Claude, Codex, Cursor, Grokbot and other MCP clients permissioned access to a LeadCapture account: building and edi'
  name: LeadCapture MCP Server
  slug: leadcapture-mcp-server
artifact_total: 18
asyncapis:
- description: ''
  name: Leadcapture Io Webhooks Catalog
  slug: leadcapture-io-webhooks-catalog
common:
- group: build
  href: https://artifacts.apis.io/leadcapture-io/integrations/leadcapture-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/leadcapture-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/leadcapture-io/rate-limits/leadcapture-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadcapture-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/leadcapture-io/plans/leadcapture-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadcapture-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadcapture-io/rules/leadcapture-io-rules.yml
  title: ''
  type: Spectral
  url: rules/leadcapture-io-rules.yml
- group: design
  href: https://artifacts.apis.io/leadcapture-io/json-ld/leadcapture-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadcapture-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadcapture-io/vocabulary/leadcapture-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadcapture-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/leadcapture-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leadcapture-io/asyncapi/leadcapture-io-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/leadcapture-io-webhooks-catalog.yml
- group: design
  href: https://artifacts.apis.io/leadcapture-io/data-model/leadcapture-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadcapture-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadcapture-io/conventions/leadcapture-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadcapture-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/leadcapture-io/sandbox/leadcapture-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/leadcapture-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://leadcapture.io/compliance/
- group: auth
  href: https://artifacts.apis.io/leadcapture-io/authentication/leadcapture-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadcapture-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leadcapture-io/scopes/leadcapture-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leadcapture-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/leadcapture-io/lifecycle/leadcapture-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leadcapture-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leadcapture-io/conformance/leadcapture-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadcapture-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadcapture-io/llms/leadcapture-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadcapture-io-llms.txt
- group: build
  href: https://artifacts.apis.io/leadcapture-io/mcp/leadcapture-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/leadcapture-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/leadcapture-io/mcp/leadcapture-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadcapture-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadcapture-io/well-known/leadcapture-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadcapture-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadcapture-io/hosts/leadcapture-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leadcapture-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadcapture-io/vendors/leadcapture-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/leadcapture-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/leadcapture-io/packages/leadcapture-io-packages.yml
  title: ''
  type: SDKs
  url: packages/leadcapture-io-packages.yml
- group: build
  href: https://artifacts.apis.io/leadcapture-io/packages/leadcapture-io-packages.yml
  title: ''
  type: Packages
  url: packages/leadcapture-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.leadcapture.io/category/273-getting-started
- group: company
  title: ''
  type: Website
  url: https://leadcapture.io/
- group: auth
  href: https://artifacts.apis.io/leadcapture-io/security/leadcapture-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leadcapture-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leadcapture-io/security/leadcapture-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadcapture-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leadcapture.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.leadcapture.io/collection/270-leadcapture-help-center
- group: company
  title: ''
  type: Blog
  url: https://leadcapture.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://leadcapture.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://leadcapture.io/login/
- group: start
  title: ''
  type: SignUp
  url: https://my.leadcapture.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadcapture.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadcapture.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leadcaptureio
- group: build
  title: ''
  type: Integrations
  url: https://leadcapture.io/integrations/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://leadcapture.io/privacy-policy/
- group: other
  title: ''
  type: DataResidency
  url: https://leadcapture.io/privacy-policy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://my.leadcapture.io/api/mcp
  - status: 200
    url: https://leadcapture.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: LeadCapture (LeadCapture.io) is lead capture software for lead generators -- lead sellers, lead gen agencies and in-house teams in mortgage, insurance, home services and legal -- for building lead capture pages, forms, quizzes and funnels, verifying email and phone at the point of capture, enriching and scoring leads, and routing them to buyers, distribution platforms and CRMs. Developers and agents reach it through an Enterprise pull-based Data API for warehouse syncs, outbound lead webhooks, and a remote MCP server (OAuth 2.1 or scoped API keys) that lets Claude, Codex, Cursor and other agents build funnels, fix lead delivery, run A/B tests and audit an account.
image: https://leadcapture.io/og-default.png
json_schemas:
- name: GetV1DataLeadsIdResponse
  property_count: 4
  slug: leadcapture-io-get-v1-data-leads-id-response
- name: GetV1DataLeadsResponse
  property_count: 3
  slug: leadcapture-io-get-v1-data-leads-response
jsonld:
- class_count: 2
  name: Leadcapture Io Context
  property_count: 7
  slug: leadcapture-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at my.leadcapture.io over streamable HTTP requiring OAuth; 32 tools listed.
  name: LeadCapture MCP Server
  slug: leadcapture-mcp-server
modified: '2026-12-25'
name: LeadCapture
nav: Providers
network: true
overview: 'LeadCapture is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Data API, and 1 more. Tagged areas include Company, Lead Generation, Lead Capture, Forms, and Funnels.


  The LeadCapture catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LeadCapture''s developer surface includes sandbox, authentication, getting-started guide, documentation, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: LeadCapture Plans Pricing
  plan_count: 5
  slug: leadcapture-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: LeadCapture Rate Limits
  slug: leadcapture-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LeadCapture API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: leadcapture-io-rules
scopes:
- name: LeadCapture Scopes
  scope_count: 9
  slug: leadcapture-io-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 15.1
      score: 41.1
      weight: 0.15
    base: 50.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.13
  coverage:
    artifact_dirs: 26
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 29.7
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 31.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LeadCapture Authentication
  slug: leadcapture-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LeadCapture Domain Security
  slug: leadcapture-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: LeadCapture Trust Center
  slug: leadcapture-io-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: lead-funnel-builder
  slug: leadcapture-io-lead-funnel-builder
  url: https://artifacts.apis.io/leadcapture-io/skills/leadcapture-io-lead-funnel-builder.md
- name: lead-funnel-optimizer
  slug: leadcapture-io-lead-funnel-optimizer
  url: https://artifacts.apis.io/leadcapture-io/skills/leadcapture-io-lead-funnel-optimizer.md
- name: lead-response-contact-rates
  slug: leadcapture-io-lead-response-contact-rates
  url: https://artifacts.apis.io/leadcapture-io/skills/leadcapture-io-lead-response-contact-rates.md
- name: leadcapture-sync-leads-to-warehouse
  slug: leadcapture-io-sync-leads-to-warehouse
  url: https://artifacts.apis.io/leadcapture-io/skills/leadcapture-io-sync-leads-to-warehouse.md
slug: leadcapture-io
tags:
- Company
- Lead Generation
- Lead Capture
- Forms
- Funnels
- Landing Pages
- Marketing
- MCP
- Webhook
- Data API
website: https://leadcapture.io/
---
