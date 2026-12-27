---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://parsagon.io/api
  baseurl_source: declared
  description: 'Search and retrieve Parsagon''s daily-updated political monitoring data: Quick Search and Advanced Search over government publications with AI-generated reports, standalone report generation, category '
  name: Parsagon API
  slug: parsagon-api
- description: Remote, unauthenticated Mintlify-hosted MCP server over the Parsagon API documentation, with tools to search the docs, read pages from a read-only documentation filesystem and submit feedback. It answ
  name: Parsagon Documentation MCP Server
  slug: parsagon-docs-mcp
artifact_total: 17
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parsagon.io/ai-tools/claude-code
- group: design
  href: https://artifacts.apis.io/parsagon/rules/parsagon-rules.yml
  title: ''
  type: Spectral
  url: rules/parsagon-rules.yml
- group: design
  href: https://artifacts.apis.io/parsagon/json-ld/parsagon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parsagon-context.jsonld
- group: design
  href: https://artifacts.apis.io/parsagon/vocabulary/parsagon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parsagon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parsagon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parsagon/data-model/parsagon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parsagon-data-model.yml
- group: design
  href: https://artifacts.apis.io/parsagon/conventions/parsagon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parsagon-conventions.yml
- group: start
  href: https://artifacts.apis.io/parsagon/sandbox/parsagon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/parsagon-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/parsagon/authentication/parsagon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parsagon-authentication.yml
- group: operate
  href: https://artifacts.apis.io/parsagon/lifecycle/parsagon-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/parsagon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parsagon/lifecycle/parsagon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parsagon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parsagon/errors/parsagon-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/parsagon-error-codes.yml
- group: design
  href: https://artifacts.apis.io/parsagon/conformance/parsagon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parsagon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parsagon/llms/parsagon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parsagon-llms.txt
- group: other
  href: https://artifacts.apis.io/parsagon/a2a/parsagon-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/parsagon-a2a.yml
- group: build
  href: https://artifacts.apis.io/parsagon/mcp/parsagon-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/parsagon-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/parsagon/mcp/parsagon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parsagon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parsagon/well-known/parsagon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parsagon-well-known.yml
- group: other
  href: https://artifacts.apis.io/parsagon/hosts/parsagon-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parsagon-hosts.yml
- group: other
  href: https://artifacts.apis.io/parsagon/vendors/parsagon-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parsagon-vendors.yml
- group: build
  href: https://artifacts.apis.io/parsagon/packages/parsagon-packages.yml
  title: ''
  type: SDKs
  url: packages/parsagon-packages.yml
- group: build
  href: https://artifacts.apis.io/parsagon/packages/parsagon-packages.yml
  title: ''
  type: Packages
  url: packages/parsagon-packages.yml
- group: company
  title: ''
  type: Website
  url: https://parsagon.io/
- group: auth
  href: https://artifacts.apis.io/parsagon/security/parsagon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsagon-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parsagon.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parsagon.io/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://parsagon.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Parsagon
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parsagon.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parsagon.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parsagon/
created: '2026-12-23'
description: 'Parsagon is a global policy intelligence company (Y Combinator) whose AI monitors legislation, regulations, government publications and news across 70+ countries and turns them into alerts, briefings and reports for public affairs, policy and compliance teams. Its Data API gives programmatic access to that daily-updated dataset: quick and advanced natural-language searches with AI-generated reports, category source feeds, transcripts of public hearings and debates, a legislative bill tracker and usage reporting, authenticated with an API key. Its Mintlify documentation publishes llms.txt, an A2A agent card, an Agent Skill and a documentation MCP server.'
image: https://parsagon.io/static/images/logo192.png
json_schemas:
- name: GetApiEventsV1SearchResponse
  property_count: 9
  slug: parsagon-get-api-events-v1-search-response
- name: GetApiLegislativeV1BillsResponse
  property_count: 26
  slug: parsagon-get-api-legislative-v1-bills-response
- name: GetApiTranscriptsV1Categories2SearchResponse2
  property_count: 7
  slug: parsagon-get-api-transcripts-v1-categories2-search-response2
- name: GetApiTranscriptsV1RequestsIdUntilResponse
  property_count: 12
  slug: parsagon-get-api-transcripts-v1-requests-id-until-response
- name: PostApiEventsV1QuickSearchResponse
  property_count: 3
  slug: parsagon-post-api-events-v1-quick-search-response
- name: PostApiEventsV1SearchResponse
  property_count: 16
  slug: parsagon-post-api-events-v1-search-response
jsonld:
- class_count: 27
  name: Parsagon Context
  property_count: 70
  slug: parsagon-context
layout: provider
mcp_servers:
- description: 'Mintlify-hosted MCP server over the Parsagon API documentation (search, read-only docs filesystem, feedback). It answers questions about the API; it does NOT call the Parsagon data API itself. No MCP '
  name: Parsagon API documentation MCP server
  slug: parsagon-api-documentation-mcp-server
modified: '2026-12-23'
name: Parsagon
nav: Providers
network: true
overview: 'Parsagon is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Policy Intelligence, Government Data, Legislation, and Regulatory Monitoring.


  The Parsagon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parsagon''s developer surface includes getting-started guide, sandbox, authentication, documentation, API reference, engineering blog, and 25 more developer resources.'
plans:
- name: Parsagon Plans Pricing
  plan_count: 0
  slug: parsagon-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Parsagon Rate Limits
  slug: parsagon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Parsagon API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: parsagon-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 13.3
      score: 19.5
      weight: 0.15
    base: 35.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 11.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Parsagon Authentication
  slug: parsagon-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Parsagon Domain Security
  slug: parsagon-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 2
skills:
- name: parsagon-monitor-policy
  slug: parsagon-monitor-policy
  url: https://artifacts.apis.io/parsagon/skills/parsagon-monitor-policy.md
- name: parsagon-track-bill
  slug: parsagon-track-bill
  url: https://artifacts.apis.io/parsagon/skills/parsagon-track-bill.md
slug: parsagon
tags:
- Company
- Policy Intelligence
- Government Data
- Legislation
- Regulatory Monitoring
- Public Affairs
- Artificial Intelligence
- Compliance
website: https://parsagon.io/
---
