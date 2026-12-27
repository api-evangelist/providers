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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Avina Agentic Access
  operation_count: 34
  slug: avina-agentic-access
  summary_line: 34 operations · 15 acting
api_count: 2
apis:
- baseURL: https://api.avina.io/v1
  baseurl_source: declared
  description: Check an API key, read the workspace's balance, and see charges by client.
  name: Avina Account API
  slug: avina-account-api
- baseURL: https://api.avina.io/v1
  baseurl_source: declared
  description: Ask a question and get an answer with citations.
  name: Avina Answers API
  slug: avina-answers-api
- baseURL: https://api.avina.io/v1
  baseurl_source: declared
  description: Find companies that match a description or structured conditions.
  name: Avina Company search API
  slug: avina-company-search-api
- baseURL: https://api.avina.io/v1
  baseurl_source: declared
  description: Fill in fields for companies and people you already have.
  name: Avina Enrichment API
  slug: avina-enrichment-api
- baseURL: https://api.avina.io/v1
  baseurl_source: declared
  description: Find people by role, location, skills and employer.
  name: Avina People search API
  slug: avina-people-search-api
- baseURL: https://api.avina.io/v1
  baseurl_source: declared
  description: Saved contact-targeting settings used to find people at matching companies.
  name: Avina Personas API
  slug: avina-personas-api
- baseURL: https://api.avina.io/v1
  baseurl_source: declared
  description: The Workspaces API from Avina, for workspaces.
  name: Avina Workspaces API
  slug: avina-workspaces-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/avina/agentic-access/avina-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avina-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/avina/rate-limits/avina-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avina-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/avina/plans/avina-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avina-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/avina/rules/avina-rules.yml
  title: ''
  type: Spectral
  url: rules/avina-rules.yml
- group: design
  href: https://artifacts.apis.io/avina/json-ld/avina-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/avina-context.jsonld
- group: design
  href: https://artifacts.apis.io/avina/vocabulary/avina-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/avina-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/avina/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/avina/data-model/avina-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avina-data-model.yml
- group: operate
  href: https://artifacts.apis.io/avina/changelog/avina-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avina-changelog.yml
- group: design
  href: https://artifacts.apis.io/avina/conventions/avina-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/avina-conventions.yml
- group: design
  href: https://artifacts.apis.io/avina/conventions/avina-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avina-conventions.yml
- group: auth
  href: https://artifacts.apis.io/avina/authentication/avina-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avina-authentication.yml
- group: design
  href: https://artifacts.apis.io/avina/lifecycle/avina-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avina-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avina/errors/avina-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avina-problem-types.yml
- group: design
  href: https://artifacts.apis.io/avina/conformance/avina-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avina-conformance.yml
- group: other
  href: https://artifacts.apis.io/avina/overlays/avina-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avina-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/avina/llms/avina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avina-llms.txt
- group: agent
  href: https://artifacts.apis.io/avina/llms/avina-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avina-data-llms.txt
- group: other
  href: https://artifacts.apis.io/avina/a2a/avina-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/avina-a2a.yml
- group: build
  href: https://artifacts.apis.io/avina/mcp/avina-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/avina-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/avina/mcp/avina-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avina-mcp.yml
- group: agent
  href: https://artifacts.apis.io/avina/well-known/avina-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avina-well-known.yml
- group: other
  href: https://artifacts.apis.io/avina/hosts/avina-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avina-hosts.yml
- group: build
  href: https://artifacts.apis.io/avina/integrations/avina-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/avina-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/avina/vendors/avina-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avina-vendors.yml
- group: build
  href: https://artifacts.apis.io/avina/packages/avina-packages.yml
  title: ''
  type: SDKs
  url: packages/avina-packages.yml
- group: build
  href: https://artifacts.apis.io/avina/packages/avina-packages.yml
  title: ''
  type: Packages
  url: packages/avina-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://avina.io/signals-library/privacy-compliance-web-updates
- group: auth
  href: https://artifacts.apis.io/avina/security/avina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avina.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.avina.io/data/roles/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.avina.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.avina.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.avina.io/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.avina.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.avina.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.avina.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.avina.io
- group: design
  title: ''
  type: Webhooks
  url: https://www.avina.io/integrations/webhooks
- group: build
  title: ''
  type: Integrations
  url: https://www.avina.io/integrations
- group: start
  title: ''
  type: SignUp
  url: https://app.avina.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.avina.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avina.io/terms
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.delve.co/avina
- group: operate
  title: ''
  type: Support
  url: mailto:support@avina.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avinaio
- group: other
  title: ''
  type: X
  url: https://x.com/avinaio
created: '2026-12-09'
description: 'Avina (Avina, Inc.) is a Y Combinator-backed, AI-powered go-to-market platform that helps B2B sales teams find, prioritize and engage high-intent prospects using real-time buying signals, AI-powered scoring and automated workflows. It integrates with CRMs and sends buying-signal data to any endpoint via webhooks, and offers the Avina API, a REST API for company and people search with one schema and one key: start a search, poll its status and read verified results without integrating each data provider separately.'
image: https://www.avina.io/images/webclip.png
json_schemas:
- name: CompanyEnrich
  property_count: 8
  slug: avina-company-enrich
- name: CompanySearchCreate
  property_count: 15
  slug: avina-company-search-create
- name: CompanySearch
  property_count: 29
  slug: avina-company-search
- name: EnrichmentRun
  property_count: 25
  slug: avina-enrichment-run
- name: PeopleEnrich
  property_count: 10
  slug: avina-people-enrich
- name: PeopleSearch
  property_count: 30
  slug: avina-people-search
- name: PersonaCreate
  property_count: 6
  slug: avina-persona-create
- name: Persona
  property_count: 10
  slug: avina-persona
- name: PersonaUpdate
  property_count: 6
  slug: avina-persona-update
- name: Usage
  property_count: 6
  slug: avina-usage
- name: WorkspaceCreate
  property_count: 5
  slug: avina-workspace-create
- name: Workspace
  property_count: 10
  slug: avina-workspace
jsonld:
- class_count: 63
  name: Avina Context
  property_count: 160
  slug: avina-context
layout: provider
mcp_servers:
- description: Avina's hosted Model Context Protocol server, giving Claude, Codex and other MCP clients live access to an Avina workspace (accounts, contacts, leads, audiences, personas, automations, AI Sequences, s
  name: Avina MCP Server
  slug: avina
modified: '2026-12-09'
name: Avina
nav: Providers
network: true
overview: 'Avina publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Answers API, Company search API, and 4 more. Tagged areas include Company, Sales Intelligence, Buying Signals, Go-To-Market, and B2B Data.


  The Avina catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Avina''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Avina Plans Pricing
  plan_count: 4
  slug: avina-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Avina Rate Limits
  slug: avina-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Avina API Rules
  rule_count: 50
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 5
  slug: avina-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 68.5
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 54.8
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
      marker_coverage: 28.6
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Avina Authentication
  slug: avina-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Avina Domain Security
  slug: avina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: avina-company-search
  slug: avina-company-search
  url: https://artifacts.apis.io/avina/skills/avina-company-search.md
- name: avina-enrich-records
  slug: avina-enrich-records
  url: https://artifacts.apis.io/avina/skills/avina-enrich-records.md
- name: avina-manage-personas
  slug: avina-manage-personas
  url: https://artifacts.apis.io/avina/skills/avina-manage-personas.md
- name: avina-people-search
  slug: avina-people-search
  url: https://artifacts.apis.io/avina/skills/avina-people-search.md
slug: avina
tags:
- Company
- Sales Intelligence
- Buying Signals
- Go-To-Market
- B2B Data
- Lead Generation
- Artificial Intelligence
- Sales
website: https://www.avina.io
---
