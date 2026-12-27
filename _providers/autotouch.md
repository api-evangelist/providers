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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 256
  human_in_the_loop: 3
  name: Autotouch AI Agentic Access
  operation_count: 455
  slug: autotouch-agentic-access
  summary_line: 455 operations · 256 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Hosted remote MCP server for working an Autotouch workspace from ChatGPT, Claude, Claude Code and other MCP clients. It uses Streamable HTTP and OAuth sign-in with a consent screen, so no API key is n
  name: Autotouch MCP Server
  slug: autotouch-mcp
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The actions API from Autotouch AI, for actions.
  name: Autotouch AI Actions API
  slug: autotouch-actions-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The auth API from Autotouch AI, for auth.
  name: Autotouch AI Auth API
  slug: autotouch-auth-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The capacity API from Autotouch AI, for capacity.
  name: Autotouch AI Capacity API
  slug: autotouch-capacity-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The crm API from Autotouch AI, for crm.
  name: Autotouch AI CRM API
  slug: autotouch-crm-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The discovery API from Autotouch AI, for discovery.
  name: Autotouch AI Discovery API
  slug: autotouch-discovery-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The integrations API from Autotouch AI, for integrations.
  name: Autotouch AI Integrations API
  slug: autotouch-integrations-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The learnings API from Autotouch AI, for learnings.
  name: Autotouch AI Learnings API
  slug: autotouch-learnings-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The list_builds API from Autotouch AI, for list_builds.
  name: Autotouch AI List Builds API
  slug: autotouch-list-builds-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The notes API from Autotouch AI, for notes.
  name: Autotouch AI Notes API
  slug: autotouch-notes-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The outreach API from Autotouch AI, for outreach.
  name: Autotouch AI Outreach API
  slug: autotouch-outreach-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The quick_actions API from Autotouch AI, for quick_actions.
  name: Autotouch AI Quick Actions API
  slug: autotouch-quick-actions-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The reporting API from Autotouch AI, for reporting.
  name: Autotouch AI Reporting API
  slug: autotouch-reporting-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The research API from Autotouch AI, for research.
  name: Autotouch AI Research API
  slug: autotouch-research-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The research_table API from Autotouch AI, for research_table.
  name: Autotouch AI Research Table API
  slug: autotouch-research-table-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The search API from Autotouch AI, for search.
  name: Autotouch AI Search API
  slug: autotouch-search-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The sequences API from Autotouch AI, for sequences.
  name: Autotouch AI Sequences API
  slug: autotouch-sequences-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The settings API from Autotouch AI, for settings.
  name: Autotouch AI Settings API
  slug: autotouch-settings-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The signals API from Autotouch AI, for signals.
  name: Autotouch AI Signals API
  slug: autotouch-signals-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The tasks API from Autotouch AI, for tasks.
  name: Autotouch AI Tasks API
  slug: autotouch-tasks-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The webhooks API from Autotouch AI, for webhooks.
  name: Autotouch AI Webhooks API
  slug: autotouch-webhooks-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The workflows API from Autotouch AI, for workflows.
  name: Autotouch AI Workflows API
  slug: autotouch-workflows-api
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: The workspaces API from Autotouch AI, for workspaces.
  name: Autotouch AI Workspaces API
  slug: autotouch-workspaces-api
artifact_total: 46
asyncapis:
- description: ''
  name: Autotouch Webhooks
  slug: autotouch-webhooks
common:
- group: other
  href: https://artifacts.apis.io/autotouch/overlays/autotouch-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autotouch-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/autotouch/agentic-access/autotouch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autotouch-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/autotouch/changelog/autotouch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autotouch-changelog.yml
- group: design
  href: https://artifacts.apis.io/autotouch/conventions/autotouch-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autotouch-conventions.yml
- group: design
  href: https://artifacts.apis.io/autotouch/conventions/autotouch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autotouch-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.autotouch.ai/security
- group: auth
  href: https://artifacts.apis.io/autotouch/scopes/autotouch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autotouch-scopes.yml
- group: design
  href: https://artifacts.apis.io/autotouch/lifecycle/autotouch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autotouch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autotouch/errors/autotouch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autotouch-problem-types.yml
- group: build
  href: https://artifacts.apis.io/autotouch/integrations/autotouch-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/autotouch-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/autotouch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/autotouch/packages/autotouch-packages.yml
  title: ''
  type: SDKs
  url: packages/autotouch-packages.yml
- group: build
  href: https://artifacts.apis.io/autotouch/packages/autotouch-packages.yml
  title: ''
  type: Packages
  url: packages/autotouch-packages.yml
- group: auth
  href: https://artifacts.apis.io/autotouch/security/autotouch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autotouch-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/autotouch/plans/autotouch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autotouch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autotouch/rules/autotouch-rules.yml
  title: ''
  type: Spectral
  url: rules/autotouch-rules.yml
- group: design
  href: https://artifacts.apis.io/autotouch/json-ld/autotouch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autotouch-context.jsonld
- group: design
  href: https://artifacts.apis.io/autotouch/vocabulary/autotouch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autotouch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/autotouch/asyncapi/autotouch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autotouch-webhooks.yml
- group: design
  href: https://artifacts.apis.io/autotouch/data-model/autotouch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autotouch-data-model.yml
- group: build
  href: https://artifacts.apis.io/autotouch/cli/autotouch-cli.yml
  title: ''
  type: CLI
  url: cli/autotouch-cli.yml
- group: auth
  href: https://artifacts.apis.io/autotouch/authentication/autotouch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autotouch-authentication.yml
- group: design
  href: https://artifacts.apis.io/autotouch/conformance/autotouch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autotouch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autotouch/llms/autotouch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autotouch-llms.txt
- group: agent
  href: https://artifacts.apis.io/autotouch/well-known/autotouch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autotouch-well-known.yml
- group: other
  href: https://artifacts.apis.io/autotouch/hosts/autotouch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autotouch-hosts.yml
- group: other
  href: https://artifacts.apis.io/autotouch/vendors/autotouch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/autotouch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autotouch.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.autotouch.ai/security
- group: company
  title: ''
  type: Blog
  url: https://www.autotouch.ai/blog
- group: auth
  href: https://artifacts.apis.io/autotouch/security/autotouch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autotouch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autotouch.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.autotouch.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.autotouch.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.autotouch.ai/docs/api/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.autotouch.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Autotouch-AI
- group: start
  title: ''
  type: SignUp
  url: https://app.autotouch.ai/signup
- group: build
  title: ''
  type: Integrations
  url: https://www.autotouch.ai/integrations
- group: other
  title: ''
  type: DataResidency
  url: https://www.autotouch.ai/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.autotouch.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autotouch.ai/privacy-policy
created: '2026-12-05'
description: Autotouch AI is an AI-first sales engagement platform for growing sales teams. Its agents research accounts, find verified emails and mobile numbers, build multichannel sequences and queue parallel-dialer calls, with rep approval before anything goes out. Developers and agents can work the same data through a REST API with a published OpenAPI, a CLI, outbound webhooks, and a hosted remote MCP server that connects ChatGPT, Claude and other clients over Streamable HTTP with OAuth. Plans start at $299/month, and API access is included on Growth and Custom Enterprise.
image: https://www.autotouch.ai/og-image-v2.png
json_schemas:
- name: EnrichmentConfig
  property_count: 26
  slug: autotouch-enrichment-config
- name: FormatterConfig
  property_count: 14
  slug: autotouch-formatter-config
- name: PhoneFinderConfig
  property_count: 19
  slug: autotouch-phone-finder-config
- name: PostApiBlacklistRequest
  property_count: 3
  slug: autotouch-post-api-blacklist-request
- name: PostApiTablesRequest
  property_count: 1
  slug: autotouch-post-api-tables-request
- name: PostApiTablesTableIdColumnsColumnIdRunRequest
  property_count: 4
  slug: autotouch-post-api-tables-table-id-columns-column-id-run-request
- name: SequenceRequest
  property_count: 23
  slug: autotouch-sequence-request
- name: SequenceStep
  property_count: 27
  slug: autotouch-sequence-step
- name: SignalWorkspaceItem
  property_count: 46
  slug: autotouch-signal-workspace-item
jsonld:
- class_count: 120
  name: Autotouch Context
  property_count: 414
  slug: autotouch-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.autotouch.ai over streamable HTTP requiring OAuth; 199 tools listed.
  name: Autotouch AI MCP Server
  slug: ai-autotouch-autotouch
modified: '2026-12-24'
name: Autotouch AI
nav: Providers
network: true
overview: 'Autotouch AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Actions API, Auth API, Capacity API, and 20 more. Tagged areas include Artificial Intelligence, Sales Engagement, Automation, Outbound, and B2B.


  The Autotouch AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Autotouch AI''s developer surface includes changelog, CLI, authentication, engineering blog, documentation, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: Autotouch AI Plans Pricing
  plan_count: 3
  slug: autotouch-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Autotouch AI Rate Limits
  slug: autotouch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Autotouch AI API Rules
  rule_count: 55
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 20
  slug: autotouch-rules
scopes:
- name: Autotouch AI Scopes
  scope_count: 43
  slug: autotouch-scopes
  summary_line: 43 scopes
score:
  band: exemplar
  composite: 75.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.41
      facet: regulatory
      mean: 15.1
      score: 44.5
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 61.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.97
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.1
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 78.4
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/autotouch/autotouch-2026-12-08T193424.png
security:
- kind: authentication
  name: Autotouch AI Authentication
  slug: autotouch-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Autotouch AI Domain Security
  slug: autotouch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Autotouch AI Trust Center
  slug: autotouch-trust-center
  summary_line: Google CASA Tier 2
skill_count: 3
skills:
- name: autotouch-enroll-leads-in-sequence
  slug: autotouch-enroll-leads-in-sequence
  url: https://artifacts.apis.io/autotouch/skills/autotouch-enroll-leads-in-sequence.md
- name: autotouch-propose-and-activate-play
  slug: autotouch-propose-and-activate-play
  url: https://artifacts.apis.io/autotouch/skills/autotouch-propose-and-activate-play.md
- name: autotouch-write-research-table-rows
  slug: autotouch-write-research-table-rows
  url: https://artifacts.apis.io/autotouch/skills/autotouch-write-research-table-rows.md
slug: autotouch
tags:
- Artificial Intelligence
- Sales Engagement
- Automation
- Outbound
- B2B
- CRM
- MCP
website: https://www.autotouch.ai
---
