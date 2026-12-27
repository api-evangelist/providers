---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ffpipe Agentic Access
  operation_count: 18
  slug: ffpipe-dev-agentic-access
  summary_line: 18 operations · 6 acting
api_count: 1
apis:
- baseURL: https://ffpipe.dev
  baseurl_source: declared
  description: Unpaid, cacheable descriptions of this service.
  name: ffpipe Discovery API
  slug: ffpipe-dev-discovery-api
- baseURL: https://ffpipe.dev
  baseurl_source: declared
  description: Free, one-way channel for capability requests, bug reports and feedback. Requests for operations ffpipe does not offer yet are aggregated and drive what gets built next.
  name: ffpipe Feedback API
  slug: ffpipe-dev-feedback-api
- baseURL: https://ffpipe.dev
  baseurl_source: declared
  description: Paid job submission and free status polling.
  name: ffpipe Jobs API
  slug: ffpipe-dev-jobs-api
- baseURL: https://ffpipe.dev
  baseurl_source: declared
  description: The same job API as MCP tools (Model Context Protocol, streamable HTTP). JSON-RPC, so the operation below is a pointer, not a full description — connect an MCP client and list the tools.
  name: ffpipe MCP API
  slug: ffpipe-dev-mcp-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/ffpipe-dev/capabilities/ffpipe-dev-capability-edges.yml
  title: ffpipe Business Capability Map
  type: CapabilityMap
  url: capabilities/ffpipe-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ffpipe-dev/agentic-access/ffpipe-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ffpipe-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ffpipe-dev/rules/ffpipe-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/ffpipe-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/ffpipe-dev/json-ld/ffpipe-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ffpipe-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/ffpipe-dev/vocabulary/ffpipe-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ffpipe-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ffpipe-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ffpipe-dev/data-model/ffpipe-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ffpipe-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://ffpipe.dev/terms
- group: design
  href: https://artifacts.apis.io/ffpipe-dev/errors/ffpipe-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ffpipe-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ffpipe-dev/conformance/ffpipe-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ffpipe-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ffpipe-dev/llms/ffpipe-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ffpipe-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/ffpipe-dev/mcp/ffpipe-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ffpipe-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ffpipe-dev/mcp/ffpipe-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ffpipe-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ffpipe-dev/well-known/ffpipe-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ffpipe-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/ffpipe-dev/well-known/ffpipe-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ffpipe-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/ffpipe-dev/hosts/ffpipe-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ffpipe-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/ffpipe-dev/vendors/ffpipe-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ffpipe-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ffpipe.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ffpipe.dev/privacy
- group: auth
  href: https://artifacts.apis.io/ffpipe-dev/authentication/ffpipe-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ffpipe-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ffpipe-dev/security/ffpipe-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ffpipe-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ffpipe-dev/security/ffpipe-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ffpipe-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ffpipe.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://ffpipe.dev/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://ffpipe.dev/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://ffpipe.dev/#how
created: '2026-11-07'
description: ffpipe provides machine-payable media processing for agents, enabling video conversion at $0.02 per job, paid in USDC on base mainnet. The platform offers an API for media conversion, pricing, and integration, targeting developers and agents needing scalable media workflows.
json_schemas:
- name: FeedbackRequest
  property_count: 4
  slug: ffpipe-dev-feedback-request
- name: FramesManifest
  property_count: 4
  slug: ffpipe-dev-frames-manifest
- name: FramesRequest
  property_count: 14
  slug: ffpipe-dev-frames-request
- name: JobAccepted
  property_count: 6
  slug: ffpipe-dev-job-accepted
- name: JobStatus
  property_count: 9
  slug: ffpipe-dev-job-status
- name: ProbeRequest
  property_count: 12
  slug: ffpipe-dev-probe-request
jsonld:
- class_count: 9
  name: Ffpipe Dev Context
  property_count: 47
  slug: ffpipe-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at ffpipe.dev.
  name: ffpipe MCP Server
  slug: ffpipe-dev-mcp-yml
modified: '2026-11-07'
name: ffpipe
nav: Providers
network: true
overview: 'ffpipe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, Feedback API, Jobs API, and 1 more. Tagged areas include Media, Payments, Video, and Automation.


  The ffpipe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ffpipe''s developer surface includes authentication, API reference, pricing, getting-started guide, and 22 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: ffpipe API Rules
  rule_count: 66
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 5
  slug: ffpipe-dev-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 19.5
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.62
  coverage:
    artifact_dirs: 21
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 26.2
    discoverability: 73.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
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
    regime: Payments
    regime_id: payments
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ffpipe Authentication
  slug: ffpipe-dev-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: ffpipe Domain Security
  slug: ffpipe-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ffpipe Vulnerability Disclosure
  slug: ffpipe-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: ffpipe-dev-convert-and-download
  slug: ffpipe-dev-convert-and-download
  url: https://artifacts.apis.io/ffpipe-dev/skills/ffpipe-dev-convert-and-download.md
slug: ffpipe-dev
tags:
- Media
- Payments
- Video
- Automation
website: https://ffpipe.dev/
---
