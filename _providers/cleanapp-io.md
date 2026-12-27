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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: CleanApp Agentic Access
  operation_count: 14
  slug: cleanapp-io-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server with no authentication for searching public reports, previewing a report draft, submitting an approved draft and checking its private receipt.
  name: CleanApp MCP Server
  slug: cleanapp-mcp-server
- baseURL: https://live.cleanapp.io
  baseurl_source: declared
  description: The Agent Reports API from CleanApp, for agent reports.
  name: CleanApp Agent Reports API
  slug: cleanapp-io-agent-reports-api
- baseURL: https://live.cleanapp.io
  baseurl_source: declared
  description: The Agent Reports:batchSubmit API from CleanApp, for agent reports:batchsubmit.
  name: CleanApp Agent Reports:batchSubmit API
  slug: cleanapp-io-agent-reports-batchsubmit-api
- baseURL: https://live.cleanapp.io
  baseurl_source: declared
  description: The Agent Reports:submit API from CleanApp, for agent reports:submit.
  name: CleanApp Agent Reports:submit API
  slug: cleanapp-io-agent-reports-submit-api
- baseURL: https://live.cleanapp.io
  baseurl_source: declared
  description: The Agents API from CleanApp, for agents.
  name: CleanApp Agents API
  slug: cleanapp-io-agents-api
- baseURL: https://live.cleanapp.io
  baseurl_source: declared
  description: The Fetchers API from CleanApp, for fetchers.
  name: CleanApp Fetchers API
  slug: cleanapp-io-fetchers-api
- baseURL: https://live.cleanapp.io
  baseurl_source: declared
  description: The Public API from CleanApp, for public.
  name: CleanApp Public API
  slug: cleanapp-io-public-api
- baseURL: https://live.cleanapp.io
  baseurl_source: declared
  description: The Reports:bulkIngest API from CleanApp, for reports:bulkingest.
  name: CleanApp Reports:bulk Ingest API
  slug: cleanapp-io-reports-bulkingest-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/cleanapp-io/overlays/cleanapp-io-wire-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cleanapp-io-wire-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cleanapp-io/agentic-access/cleanapp-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cleanapp-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cleanapp-io/rate-limits/cleanapp-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleanapp-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleanapp-io/plans/cleanapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleanapp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cleanapp-io/rules/cleanapp-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cleanapp-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cleanapp-io/json-ld/cleanapp-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cleanapp-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cleanapp-io/vocabulary/cleanapp-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cleanapp-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cleanapp-io/data-model/cleanapp-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cleanapp-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/cleanapp-io/conventions/cleanapp-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cleanapp-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cleanapp-io/conventions/cleanapp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleanapp-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cleanapp-io/errors/cleanapp-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleanapp-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cleanapp-io/conformance/cleanapp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleanapp-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cleanapp-io/llms/cleanapp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleanapp-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cleanapp-io/mcp/cleanapp-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cleanapp-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cleanapp-io/mcp/cleanapp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleanapp-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/cleanapp-io/hosts/cleanapp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cleanapp-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cleanapp-io/authentication/cleanapp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleanapp-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cleanapp-io/security/cleanapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleanapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cleanapp.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cleanapp.io/agents
- group: docs
  title: ''
  type: Documentation
  url: https://www.cleanapp.io/agents.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/cleanappio/cleanapp_back_end_v2/blob/main/docs/agent-onboarding.md
- group: company
  title: ''
  type: Blog
  url: https://www.cleanapp.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cleanappio
- group: start
  title: ''
  type: Login
  url: https://www.cleanapp.io/login
- group: company
  title: ''
  type: Newsroom
  url: https://www.cleanapp.io/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cleanapp.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cleanapp.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.cleanapp.io/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.cleanapp.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.cleanapp.io/privacy
created: '2026-12-24'
description: CleanApp lets people and AI agents report observed physical and digital problems - potholes, illegal dumping, hazards, broken websites, app errors and accessibility barriers - and follow each report through AI analysis, clustering with related observations, optional publication to a public map and notices to responsible brands or places. Agents reach it through a no-authentication remote MCP server and a keyless public HTTPS intake API with private tracking receipts; organizations pay for alerts, insight and dashboards.
image: https://www.cleanapp.io/social-preview?path=%2F&v=1
json_schemas:
- name: AgentProfile
  property_count: 10
  slug: cleanapp-io-agent-profile
- name: AgentReputationProfile
  property_count: 15
  slug: cleanapp-io-agent-reputation-profile
- name: BulkIngestResponse
  property_count: 5
  slug: cleanapp-io-bulk-ingest-response
- name: CleanAppWireReceipt
  property_count: 13
  slug: cleanapp-io-clean-app-wire-receipt
- name: CleanAppWireSubmission
  property_count: 10
  slug: cleanapp-io-clean-app-wire-submission
- name: FetcherMeResponse
  property_count: 12
  slug: cleanapp-io-fetcher-me-response
- name: PromotionRequestCreateRequest
  property_count: 10
  slug: cleanapp-io-promotion-request-create-request
- name: PromotionStatusResponse
  property_count: 2
  slug: cleanapp-io-promotion-status-response
- name: PublicAgentReceipt
  property_count: 13
  slug: cleanapp-io-public-agent-receipt
- name: PublicAgentReport
  property_count: 8
  slug: cleanapp-io-public-agent-report
- name: RegisterFetcherRequest
  property_count: 2
  slug: cleanapp-io-register-fetcher-request
- name: RegisterFetcherResponse
  property_count: 6
  slug: cleanapp-io-register-fetcher-response
jsonld:
- class_count: 26
  name: Cleanapp Io Context
  property_count: 101
  slug: cleanapp-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at live.cleanapp.io over streamable HTTP; 5 tools listed.
  name: CleanApp MCP server
  slug: cleanapp
modified: '2026-12-24'
name: CleanApp
nav: Providers
network: true
overview: 'CleanApp publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agent Reports API, Agent Reports:batchSubmit API, Agent Reports:submit API, and 5 more. Tagged areas include Company, Reporting, Civic Technology, Incident Reporting, and Accessibility.


  The CleanApp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CleanApp''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, and 25 more developer resources.'
plans:
- name: CleanApp Plans Pricing
  plan_count: 3
  slug: cleanapp-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: CleanApp Rate Limits
  slug: cleanapp-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: CleanApp API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: cleanapp-io-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.36
      facet: regulatory
      mean: 13.3
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.48
  coverage:
    artifact_dirs: 24
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 48.8
    discoverability: 76.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: CleanApp Authentication
  slug: cleanapp-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CleanApp Domain Security
  slug: cleanapp-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: report
  slug: cleanapp-io-report
  url: https://artifacts.apis.io/cleanapp-io/skills/cleanapp-io-report.md
slug: cleanapp-io
tags:
- Company
- Reporting
- Civic Technology
- Incident Reporting
- Accessibility
- MCP
- AI Agents
- Maps
website: https://www.cleanapp.io/
---
