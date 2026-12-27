---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Gami Lab Agentic Access
  operation_count: 5
  slug: gamilab-ai-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: 'Public, anonymous, read-only remote MCP server (streamable HTTP) exposing the European public tenders feed to AI agents: industry listing, tender search, tender opportunity briefs, a market pulse summ'
  name: Gami Lab European Public Tenders MCP Server
  slug: eu-tenders-mcp
- description: 'Stateless, read-only remote MCP connector behind Process Scout: lists the business process areas and curated processes, returns per-process documentation guides, runs a five-question chat diagnosis, d'
  name: Process Scout MCP Server
  slug: process-scout-mcp
- baseURL: https://mcp.gamilab.ai/tenders
  baseurl_source: declared
  description: The Health API from Gami Lab, for health.
  name: Gami Lab Health API
  slug: gamilab-ai-health-api
- baseURL: https://mcp.gamilab.ai/tenders
  baseurl_source: declared
  description: The Industries API from Gami Lab, for industries.
  name: Gami Lab Industries API
  slug: gamilab-ai-industries-api
- baseURL: https://mcp.gamilab.ai/tenders
  baseurl_source: declared
  description: The Match API from Gami Lab, for match.
  name: Gami Lab Match API
  slug: gamilab-ai-match-api
- baseURL: https://mcp.gamilab.ai/tenders
  baseurl_source: declared
  description: The Search API from Gami Lab, for search.
  name: Gami Lab Search API
  slug: gamilab-ai-search-api
artifact_total: 18
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://gamilab.ai/processes/pricing-review/
- group: start
  title: ''
  type: GettingStarted
  url: https://gamilab.ai/processes/client-onboarding/
- group: agent
  href: https://artifacts.apis.io/gamilab-ai/agentic-access/gamilab-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gamilab-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gamilab-ai/plans/gamilab-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gamilab-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gamilab-ai/rules/gamilab-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gamilab-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gamilab-ai/json-ld/gamilab-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gamilab-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gamilab-ai/vocabulary/gamilab-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gamilab-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gamilab-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gamilab-ai/data-model/gamilab-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gamilab-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gamilab-ai/changelog/gamilab-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gamilab-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/gamilab-ai/conventions/gamilab-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gamilab-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gamilab-ai/authentication/gamilab-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gamilab-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/gamilab-ai/lifecycle/gamilab-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gamilab-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gamilab-ai/errors/gamilab-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gamilab-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gamilab-ai/conformance/gamilab-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gamilab-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gamilab-ai/llms/gamilab-ai-tenders-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gamilab-ai-tenders-llms.txt
- group: agent
  href: https://artifacts.apis.io/gamilab-ai/llms/gamilab-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gamilab-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/gamilab-ai/mcp/gamilab-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gamilab-ai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/gamilab-ai/hosts/gamilab-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gamilab-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gamilab-ai/vendors/gamilab-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gamilab-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/gamilab-ai/packages/gamilab-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/gamilab-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/gamilab-ai/packages/gamilab-ai-packages.yml
  title: ''
  type: Packages
  url: packages/gamilab-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/gamilab-ai/security/gamilab-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamilab-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gamilab.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://gamilab.ai/tenders/
- group: operate
  title: ''
  type: ChangeLog
  url: https://gamilab.ai/whats-new/
- group: operate
  title: ''
  type: Support
  url: https://gamilab.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gamilab.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gamilab.ai/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gamilab-ai
- group: start
  title: ''
  type: SignUp
  url: https://gamilab.ai/process-scout/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gamilab.ai/privacy/
created: '2026-12-24'
description: Gami Lab is the AI tools brand of Transparent World sp. z o.o. (Suwałki, Poland). It publishes a free, read-only European Public Tenders feed of anonymized open public procurement notices from the official TED EU register across the 27 EU member states plus Norway, Switzerland and the UK, mapped to CPV-based industries and served without login as a public MCP server, an OpenAPI 3.1 REST API, static JSON, RSS feeds and an embeddable widget, with a company-to-tender matching capability. It also ships Process Scout, a free local Claude/Codex skill and read-only MCP connector that maps a company's business processes.
image: https://gamilab.ai/assets/apple-touch-icon.png
json_schemas:
- name: MatchRequest
  property_count: 5
  slug: gamilab-ai-match-request
- name: MatchResponse
  property_count: 13
  slug: gamilab-ai-match-response
jsonld:
- class_count: 2
  name: Gamilab Ai Context
  property_count: 17
  slug: gamilab-ai-context
layout: provider
mcp_servers:
- description: ''
  name: Gami Lab MCP Server
  slug: mcp
- description: ''
  name: Gami Lab MCP Server
  slug: mcp-2
modified: '2026-12-24'
name: Gami Lab
nav: Providers
network: true
overview: 'Gami Lab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Health API, Industries API, Match API, and 3 more. Tagged areas include Company, Public Procurement, Tenders, Government, and European Union.


  The Gami Lab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gami Lab''s developer surface includes pricing, getting-started guide, changelog, authentication, documentation, support, signup flow, and 25 more developer resources.'
plans:
- name: Gami Lab Plans Pricing
  plan_count: 1
  slug: gamilab-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Gami Lab Rate Limits
  slug: gamilab-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Gami Lab API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: gamilab-ai-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.3
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.2
  coverage:
    artifact_dirs: 26
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 60.6
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Gami Lab Authentication
  slug: gamilab-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gami Lab Domain Security
  slug: gamilab-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: match-eu-tenders
  slug: gamilab-ai-match-eu-tenders
  url: https://artifacts.apis.io/gamilab-ai/skills/gamilab-ai-match-eu-tenders.md
slug: gamilab-ai
tags:
- Company
- Public Procurement
- Tenders
- Government
- European Union
- Open Data
- MCP
- Business Processes
- AI Agents
website: https://gamilab.ai/
---
