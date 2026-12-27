---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: zerowidth-ai Agentic Access
  operation_count: 26
  slug: zerowidth-ai-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 6
apis:
- baseURL: https://api.zerowidth.ai
  baseurl_source: declared
  description: The Caliper API from zerowidth-ai — 6 operation(s) for caliper.
  name: zerowidth-ai Caliper API
  slug: zerowidth-ai-caliper-api
- baseURL: https://api.zerowidth.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Flows API from zerowidth-ai — 5 operation(s) for flows.
  name: zerowidth-ai Flows API
  slug: zerowidth-ai-flows-api
- baseURL: https://api.zerowidth.ai
  baseurl_source: declared
  description: The Knowledge Bases API from zerowidth-ai — 4 operation(s) for knowledge bases.
  name: zerowidth-ai Knowledge Bases API
  slug: zerowidth-ai-knowledge-bases-api
- baseURL: https://api.zerowidth.ai
  baseurl_source: declared
  description: The Ledger API from zerowidth-ai — 2 operation(s) for ledger.
  name: zerowidth-ai Ledger API
  slug: zerowidth-ai-ledger-api
- baseURL: https://api.zerowidth.ai
  baseurl_source: declared
  description: The Shims API from zerowidth-ai — 3 operation(s) for shims.
  name: zerowidth-ai Shims API
  slug: zerowidth-ai-shims-api
- baseURL: https://api.zerowidth.ai
  baseurl_source: declared
  description: The Tasks API from zerowidth-ai — 3 operation(s) for tasks.
  name: zerowidth-ai Tasks API
  slug: zerowidth-ai-tasks-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/zerowidth-ai/agentic-access/zerowidth-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zerowidth-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zerowidth-ai/well-known/zerowidth-ai-zerowidth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zerowidth-ai-zerowidth-security.txt
- group: other
  href: https://artifacts.apis.io/zerowidth-ai/vendors/zerowidth-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zerowidth-ai-vendors.yml
- group: design
  href: https://artifacts.apis.io/zerowidth-ai/rules/zerowidth-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/zerowidth-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/zerowidth-ai/json-ld/zerowidth-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zerowidth-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/zerowidth-ai/vocabulary/zerowidth-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zerowidth-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zerowidth-ai/data-model/zerowidth-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zerowidth-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/zerowidth-ai/conformance/zerowidth-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zerowidth-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zerowidth-ai/llms/zerowidth-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zerowidth-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/zerowidth-ai/mcp/zerowidth-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zerowidth-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zerowidth-ai/well-known/zerowidth-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zerowidth-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zerowidth-ai/hosts/zerowidth-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zerowidth-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/zerowidth-ai/packages/zerowidth-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/zerowidth-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/zerowidth-ai/packages/zerowidth-ai-packages.yml
  title: ''
  type: Packages
  url: packages/zerowidth-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://zerowidth.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zerowidth.ai/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://zerowidth.statuspage.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zerowidth.ai/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zerowidth-ai
- group: auth
  href: https://artifacts.apis.io/zerowidth-ai/security/zerowidth-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerowidth-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zerowidth.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://zerowidth.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://zerowidth.ai/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://zerowidth.ai/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zerowidth.ai/for/developers
- group: commercial
  href: https://artifacts.apis.io/zerowidth-ai/terms/zerowidth-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zerowidth-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zerowidth-ai/privacy/zerowidth-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zerowidth-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zerowidth-ai/compliance/zerowidth-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zerowidth-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/zerowidth-ai/eligibility/zerowidth-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zerowidth-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zerowidth-ai/ai-preferences/zerowidth-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zerowidth-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zerowidth-ai/data-license/zerowidth-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zerowidth-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zerowidth-ai/zerowidth-mcp
created: '2026-10-29'
description: ZeroWidth helps businesses discover where AI can add value, builds custom software to implement those AI solutions, and provides measurement tools to verify impact. Their platform offers a suite of AI‑enabled services, from data pipelines to model deployment, enabling teams to integrate intelligence into existing workflows and track outcomes against business goals.
image: https://zerowidth.ai/opengraph-image.jpg?opengraph-image.0zq.x6kfs~.1r.jpg
json_schemas:
- name: Get10CaliperEvalsIdResponse
  property_count: 2
  slug: zerowidth-ai-get10-caliper-evals-id-response
- name: Get10CaliperEvalsIdRunsRunidResponse
  property_count: 2
  slug: zerowidth-ai-get10-caliper-evals-id-runs-runid-response
- name: Get10LedgerMetricsIdReadingsResponse
  property_count: 2
  slug: zerowidth-ai-get10-ledger-metrics-id-readings-response
- name: Get10LedgerMetricsResponse
  property_count: 2
  slug: zerowidth-ai-get10-ledger-metrics-response
- name: Post10CaliperEvalsIdRunsRequest
  property_count: 3
  slug: zerowidth-ai-post10-caliper-evals-id-runs-request
- name: Post10CaliperEvalsIdRunsResponse
  property_count: 1
  slug: zerowidth-ai-post10-caliper-evals-id-runs-response
- name: Post10CaliperEvalsRequest
  property_count: 3
  slug: zerowidth-ai-post10-caliper-evals-request
- name: Post10FlowsFlowuuidRunsResponse
  property_count: 3
  slug: zerowidth-ai-post10-flows-flowuuid-runs-response
- name: Post10FlowsPublicRequest
  property_count: 2
  slug: zerowidth-ai-post10-flows-public-request
- name: Post10FlowsRequest
  property_count: 2
  slug: zerowidth-ai-post10-flows-request
jsonld:
- class_count: 10
  name: Zerowidth Ai Context
  property_count: 16
  slug: zerowidth-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.zerowidth.ai.
  name: zerowidth-ai MCP Server
  slug: zerowidth-ai-mcp-yml
modified: '2026-10-29'
name: zerowidth-ai
nav: Providers
network: true
overview: 'zerowidth-ai is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Caliper API, Flows API, Knowledge Bases API, and 3 more. Tagged areas include Artificial Intelligence, Automation, Consulting, Software-as-a-Service, and Platform.


  The zerowidth-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  zerowidth-ai''s developer surface includes pricing, support, getting-started guide, and 29 more developer resources.'
plans:
- name: zerowidth-ai Plans Pricing
  plan_count: 0
  slug: zerowidth-ai-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: zerowidth-ai Rate Limits
  slug: zerowidth-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: zerowidth-ai API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: zerowidth-ai-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.89
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 29.4
    developer_ergonomics: 29.5
    discoverability: 90.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 10
      marker_coverage: 100.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zerowidth-ai/zerowidth-ai-2026-11-03T150523.png
security:
- kind: authentication
  name: zerowidth-ai Authentication
  slug: zerowidth-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: zerowidth-ai Domain Security
  slug: zerowidth-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zerowidth-ai
tags:
- Artificial Intelligence
- Automation
- Consulting
- Software-as-a-Service
- Platform
website: https://zerowidth.ai/
---
