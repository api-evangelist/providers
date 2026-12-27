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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Traces Agentic Access
  operation_count: 3
  slug: traces-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 3
apis:
- description: Verifies video motion alerts by returning the source of an alarm and bounding-box coordinates of objects of interest, filtering out noise caused by animals, insects and weather; accepts frames (filter
  name: Traces False Alarm Filtering (FAF) API
  slug: false-alarm-filtering-api
- description: Object counting and dwell-time analytics on camera video - configure counting passways and dwell-time zones per camera, then submit video for object-counting, dwell-time-summary and dwell-time-detaile
  name: Traces Counting API
  slug: counting-api
- baseURL: https://k0.traces.cloud/api/v1
  baseurl_source: declared
  description: Event processing and understanding endpoints
  name: Traces Event API
  slug: traces-event-api
- baseURL: https://k0.traces.cloud/api/v1
  baseurl_source: declared
  description: API health check endpoints
  name: Traces Health API
  slug: traces-health-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/traces/agentic-access/traces-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traces-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/traces/rules/traces-rules.yml
  title: ''
  type: Spectral
  url: rules/traces-rules.yml
- group: design
  href: https://artifacts.apis.io/traces/json-ld/traces-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traces-context.jsonld
- group: design
  href: https://artifacts.apis.io/traces/vocabulary/traces-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traces-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/traces/data-model/traces-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traces-data-model.yml
- group: design
  href: https://artifacts.apis.io/traces/conventions/traces-conventions.yml
  title: ''
  type: Conventions
  url: conventions/traces-conventions.yml
- group: start
  href: https://artifacts.apis.io/traces/sandbox/traces-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/traces-sandbox.yml
- group: design
  href: https://artifacts.apis.io/traces/lifecycle/traces-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/traces-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/traces/errors/traces-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traces-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traces/conformance/traces-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traces-conformance.yml
- group: other
  href: https://artifacts.apis.io/traces/overlays/traces-event-processing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/traces-event-processing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/traces/mcp/traces-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/traces-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/traces/mcp/traces-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/traces-mcp.yml
- group: agent
  href: https://artifacts.apis.io/traces/well-known/traces-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traces-well-known.yml
- group: other
  href: https://artifacts.apis.io/traces/hosts/traces-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/traces-hosts.yml
- group: other
  href: https://artifacts.apis.io/traces/vendors/traces-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/traces-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.traces.cloud/~gitbook/opensearch.xml
- group: auth
  href: https://artifacts.apis.io/traces/authentication/traces-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traces-authentication.yml
- group: auth
  href: https://artifacts.apis.io/traces/security/traces-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/traces-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traces/security/traces-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traces-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.traces.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.traces.cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.traces.cloud/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.traces.cloud/development-quickstart
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.traces.cloud/llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://www.traces.ai/integration
- group: auth
  title: ''
  type: Security
  url: https://www.traces.ai/platform/security-at-traces
- group: start
  title: ''
  type: Login
  url: https://www.traces.ai/log-in
- group: operate
  title: ''
  type: Contact
  url: https://www.traces.ai/contacts
- group: operate
  title: ''
  type: FAQ
  url: https://www.traces.ai/resources/faq
- group: company
  title: ''
  type: Newsroom
  url: https://www.traces.ai/resources/news
- group: company
  title: ''
  type: Careers
  url: https://www.traces.ai/careers
created: '2026-12-24'
description: Traces (traces.ai) is a Y Combinator-backed AI video analytics company that applies computer vision to existing security camera footage. Its products cover false alarm filtering, forensic people search, video understanding, advanced event understanding and counting, and it publishes a developer API documented at docs.traces.cloud, authenticated with test and production API keys issued through a Traces account manager.
image: https://cdn.prod.website-files.com/5e8c5b2c685638db176b1a70/5fcb2dd4bb426714203a5378_OpenGraph_Traces_Logo_v1.png
json_schemas:
- name: AdvancedUnderstandingResponse
  property_count: 2
  slug: traces-advanced-understanding-response
- name: ProcessEventResponse
  property_count: 2
  slug: traces-process-event-response
jsonld:
- class_count: 6
  name: Traces Context
  property_count: 22
  slug: traces-context
layout: provider
mcp_servers:
- description: Documentation MCP server for docs.traces.cloud, advertised by the provider's own llms.txt ("Agents can also search and read this documentation through its MCP server"). It is the GitBook-hosted docs M
  name: Traces API Docs MCP Server
  slug: traces-api-docs-mcp-server
modified: '2026-12-24'
name: Traces
nav: Providers
network: true
overview: 'Traces publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Event API, Health API, and 2 more. Tagged areas include Company, Artificial Intelligence, Computer Vision, Video Analytics, and Video Surveillance.


  The Traces catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Traces'' developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, FAQ, and 26 more developer resources.'
plans:
- name: Traces Plans Pricing
  plan_count: 0
  slug: traces-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Traces Rate Limits
  slug: traces-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Traces API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: traces-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.06
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 55.8
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Traces Authentication
  slug: traces-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Traces Domain Security
  slug: traces-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Traces Vulnerability Disclosure
  slug: traces-vulnerability-disclosure
  summary_line: no policy recorded
slug: traces
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Video Analytics
- Video Surveillance
- Physical Security
- False Alarm Filtering
website: https://www.traces.ai
---
