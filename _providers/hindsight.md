---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Hindsight Agentic Access
  operation_count: 12
  slug: hindsight-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://app.usehindsight.com/api/v1
  baseurl_source: declared
  description: AI-powered chat completions with competitive intelligence
  name: Hindsight Chat API
  slug: hindsight-chat-api
- baseURL: https://app.usehindsight.com/api/v1
  baseurl_source: declared
  description: Access and export deal data
  name: Hindsight Deals API
  slug: hindsight-deals-api
- baseURL: https://app.usehindsight.com/api/v1
  baseurl_source: declared
  description: Upload and manage documents
  name: Hindsight Documents API
  slug: hindsight-documents-api
- baseURL: https://app.usehindsight.com/api/v1
  baseurl_source: declared
  description: Create and manage win-loss interview requests
  name: Hindsight Interviews API
  slug: hindsight-interviews-api
- baseURL: https://app.usehindsight.com/api/v1
  baseurl_source: declared
  description: Structured Hindsight tool calls for application-controlled workflows
  name: Hindsight Tools API
  slug: hindsight-tools-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/hindsight/agentic-access/hindsight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hindsight-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hindsight/rate-limits/hindsight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hindsight-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hindsight/rules/hindsight-rules.yml
  title: ''
  type: Spectral
  url: rules/hindsight-rules.yml
- group: design
  href: https://artifacts.apis.io/hindsight/json-ld/hindsight-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hindsight-context.jsonld
- group: design
  href: https://artifacts.apis.io/hindsight/vocabulary/hindsight-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hindsight-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hindsight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hindsight/data-model/hindsight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hindsight-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hindsight/changelog/hindsight-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hindsight-changelog.yml
- group: design
  href: https://artifacts.apis.io/hindsight/conventions/hindsight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hindsight-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hindsight/scopes/hindsight-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hindsight-scopes.yml
- group: operate
  href: https://artifacts.apis.io/hindsight/lifecycle/hindsight-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/hindsight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hindsight/lifecycle/hindsight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hindsight-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hindsight/errors/hindsight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hindsight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hindsight/conformance/hindsight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hindsight-conformance.yml
- group: other
  href: https://artifacts.apis.io/hindsight/overlays/hindsight-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hindsight-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hindsight/llms/hindsight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hindsight-llms.txt
- group: other
  href: https://artifacts.apis.io/hindsight/a2a/hindsight-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hindsight-a2a.yml
- group: build
  href: https://artifacts.apis.io/hindsight/mcp/hindsight-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hindsight-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hindsight/mcp/hindsight-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hindsight-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hindsight/well-known/hindsight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hindsight-well-known.yml
- group: other
  href: https://artifacts.apis.io/hindsight/hosts/hindsight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hindsight-hosts.yml
- group: build
  href: https://artifacts.apis.io/hindsight/integrations/hindsight-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hindsight-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hindsight/vendors/hindsight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hindsight-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hindsight/authentication/hindsight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hindsight-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.usehindsight.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usehindsight.com/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usehindsight.com/integrations/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usehindsight.com/deals-quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.usehindsight.com/release-notes/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.usehindsight.com/resources/blog
- group: start
  title: ''
  type: Login
  url: https://app.usehindsight.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.usehindsight.com/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usehindsight.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usehindsight.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hindsighthq
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hindsight_ai
- group: auth
  href: https://artifacts.apis.io/hindsight/security/hindsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hindsight-domain-security.yml
created: '2026-12-16'
description: 'Hindsight (usehindsight.com, backed by Y Combinator) builds deal agents for go-to-market teams: agents that coach sales reps on live deals, keep GTM and competitive playbooks current, and report to leaders on why deals are won and lost. Its platform turns fragmented sales evidence such as calls, CRM records and documents into a verified, continuously updated deal memory of every account and deal, with win-loss analysis, extractors, ontologies and custom dashboards, queryable by AI agents over an MCP server and a REST API authenticated with workspace-scoped API keys.'
image: https://usehindsight.com/hindsight-og-image.png
json_schemas:
- name: CreateInterviewRequest
  property_count: 9
  slug: hindsight-create-interview-request
- name: CreateInterviewResponse
  property_count: 8
  slug: hindsight-create-interview-response
- name: Deal
  property_count: 19
  slug: hindsight-deal
- name: GetInterviewResponse
  property_count: 9
  slug: hindsight-get-interview-response
- name: LibraryDocumentUploadRequest
  property_count: 8
  slug: hindsight-library-document-upload-request
- name: SelectDealRequest
  property_count: 12
  slug: hindsight-select-deal-request
jsonld:
- class_count: 22
  name: Hindsight Context
  property_count: 82
  slug: hindsight-context
layout: provider
mcp_servers:
- description: Hindsight's official hosted remote MCP server (MCP 2.0, the first stable release), exposing deal research, competitive knowledge, document evidence, quantitative analysis and write-back tools over Hin
  name: Hindsight MCP Server
  slug: hindsight-mcp-server
modified: '2026-12-16'
name: Hindsight
nav: Providers
network: true
overview: 'Hindsight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Chat API, Deals API, Documents API, and 2 more. Tagged areas include Company, Sales, Revenue Intelligence, Win-Loss Analysis, and Competitive Intelligence.


  The Hindsight catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hindsight''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 31 more developer resources.'
plans:
- name: Hindsight Plans Pricing
  plan_count: 0
  slug: hindsight-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Hindsight Rate Limits
  slug: hindsight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Hindsight API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: hindsight-rules
scopes:
- name: Hindsight Scopes
  scope_count: 11
  slug: hindsight-scopes
  summary_line: 11 scopes
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.69
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 84.0
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Hindsight Authentication
  slug: hindsight-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Hindsight Domain Security
  slug: hindsight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: hindsight-add-deal-evidence
  slug: hindsight-add-deal-evidence
  url: https://artifacts.apis.io/hindsight/skills/hindsight-add-deal-evidence.md
- name: hindsight-export-deals
  slug: hindsight-export-deals
  url: https://artifacts.apis.io/hindsight/skills/hindsight-export-deals.md
- name: hindsight-run-buyer-interview
  slug: hindsight-run-buyer-interview
  url: https://artifacts.apis.io/hindsight/skills/hindsight-run-buyer-interview.md
- name: hindsight-triage-deals
  slug: hindsight-triage-deals
  url: https://artifacts.apis.io/hindsight/skills/hindsight-triage-deals.md
slug: hindsight
tags:
- Company
- Sales
- Revenue Intelligence
- Win-Loss Analysis
- Competitive Intelligence
- AI Agents
- MCP
- Go-To-Market
website: https://www.usehindsight.com/
---
