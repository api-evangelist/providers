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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 337
  human_in_the_loop: 6
  name: Nominal Agentic Access
  operation_count: 561
  slug: nominal-agentic-access
  summary_line: 561 operations · 337 acting · 6 human-in-the-loop
api_count: 63
apis:
- baseURL: https://api.gov.nominal.io/api
  baseurl_source: declared
  description: The Nominal Core REST API for hardware test and evaluation data — runs, assets, datasets and channels, ingest and streaming, compute, checklists and data review, procedures and their executions, event
  name: Nominal Core API
  slug: nominal-core-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/nominal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nominal/agentic-access/nominal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nominal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nominal/rules/nominal-rules.yml
  title: ''
  type: Spectral
  url: rules/nominal-rules.yml
- group: design
  href: https://artifacts.apis.io/nominal/json-ld/nominal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nominal-context.jsonld
- group: design
  href: https://artifacts.apis.io/nominal/vocabulary/nominal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nominal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nominal/data-model/nominal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nominal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nominal/security/nominal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nominal-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/nominal/lifecycle/nominal-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/nominal-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/nominal/hosts/nominal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nominal-hosts.yml
- group: build
  href: https://artifacts.apis.io/nominal/integrations/nominal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nominal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nominal/vendors/nominal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nominal-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://nominal.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.nominal.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://nominal.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nominal.io/home
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nominal.io/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nominal.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nominal.io/python/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nominal-io
- group: company
  title: ''
  type: Blog
  url: https://nominal.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.gov.nominal.io
- group: operate
  title: Nominal Status
  type: StatusPage
  url: https://status.nominal.io
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.nominal.io
- group: auth
  title: SOC 2 Type II, CMMC, NIST 800-171
  type: Compliance
  url: https://trust.nominal.io
- group: agent
  href: https://artifacts.apis.io/nominal/mcp/nominal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nominal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nominal/llms/nominal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nominal-llms.txt
- group: build
  href: https://artifacts.apis.io/nominal/packages/nominal-packages.yml
  title: ''
  type: Packages
  url: packages/nominal-packages.yml
- group: build
  href: https://artifacts.apis.io/nominal/packages/nominal-packages.yml
  title: ''
  type: SDKs
  url: packages/nominal-packages.yml
- group: build
  href: https://artifacts.apis.io/nominal/cli/nominal-cli.yml
  title: ''
  type: CLI
  url: cli/nominal-cli.yml
- group: auth
  href: https://artifacts.apis.io/nominal/authentication/nominal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nominal-authentication.yml
- group: design
  href: https://artifacts.apis.io/nominal/conventions/nominal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nominal-conventions.yml
- group: agent
  href: https://artifacts.apis.io/nominal/well-known/nominal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nominal-well-known.yml
- group: design
  href: https://artifacts.apis.io/nominal/conformance/nominal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nominal-conformance.yml
- group: design
  href: https://artifacts.apis.io/nominal/lifecycle/nominal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nominal-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nominal/changelog/nominal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nominal-changelog.yml
- group: auth
  href: https://artifacts.apis.io/nominal/security/nominal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nominal-domain-security.yml
- group: other
  href: https://artifacts.apis.io/nominal/compliance/nominal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nominal-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/nominal-io/skills
created: '2026-07-17'
description: Nominal is the unified software suite for testing and operating advanced hardware — flight systems, satellites, robotics, energy, and other mission-critical engineering programs. Nominal Core is a collaborative workspace that captures, monitors, and analyzes multimodal test data (telemetry, logs, video, and simulation results) across datasets, runs, assets, channels, workbooks, and checklists, while Nominal Connect runs at the edge to read from and write to instruments in real time from Python. Nominal exposes an open Conjure-based REST API at api.gov.nominal.io/api, with first-party SDKs for Python, Rust (and the nom CLI), Go, and LabVIEW, plus a documentation MCP server for AI clients. Backed by Founders Fund, General Catalyst, Lightspeed Venture Partners, and Lux Capital.
image: https://nominal.io/favicon.ico
json_schemas:
- name: ComputeNodeResponse
  property_count: 36
  slug: nominal-compute-node-response
- name: CreateAssetRequest
  property_count: 13
  slug: nominal-create-asset-request
- name: CreateDataset
  property_count: 15
  slug: nominal-create-dataset
- name: EnrichedDataset
  property_count: 28
  slug: nominal-enriched-dataset
- name: PostApiComputeV2ComputeBatchRequest
  property_count: 1
  slug: nominal-post-api-compute-v2-compute-batch-request
- name: PostApiComputeV2ComputeParameterizedRequest
  property_count: 5
  slug: nominal-post-api-compute-v2-compute-parameterized-request
- name: PostApiComputeV2ComputewithunitsRequest
  property_count: 4
  slug: nominal-post-api-compute-v2-computewithunits-request
- name: PostComputeV2ComputeParameterizedRequest
  property_count: 19
  slug: nominal-post-compute-v2-compute-parameterized-request
- name: PostComputeV2ComputeRequest
  property_count: 24
  slug: nominal-post-compute-v2-compute-request
- name: PutApiDataSourceConnectionV1ConnectionRidRequest
  property_count: 9
  slug: nominal-put-api-data-source-connection-v1-connection-rid-request
- name: SearchCheckAlertsRequest
  property_count: 18
  slug: nominal-search-check-alerts-request
- name: SearchFilteredChannelsRequest
  property_count: 10
  slug: nominal-search-filtered-channels-request
jsonld:
- class_count: 53
  name: Nominal Context
  property_count: 59
  slug: nominal-context
layout: provider
mcp_servers:
- description: Nominal's hosted documentation MCP server for AI clients (Claude Code, Cursor, etc.). Serves the Nominal docs corpus over MCP so agents can retrieve product, SDK, and API-reference guidance. This is a
  name: Nominal MCP Server
  slug: nominal-docs
modified: '2026-12-03'
name: Nominal
nav: Providers
network: true
overview: 'Nominal publishes 63 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Core API. Tagged areas include Company, Deep Tech, Test and Measurement, Hardware, and Aerospace.


  The Nominal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nominal''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, CLI, authentication, and 31 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Nominal API Rules
  rule_count: 53
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 15
  slug: nominal-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 50.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.57
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 47.9
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 50.0
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 50.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: cmmc
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/nominal/nominal-2026-08-07T185449.png
security:
- kind: authentication
  name: Nominal Authentication
  slug: nominal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nominal Domain Security
  slug: nominal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Nominal Trust Center
  slug: nominal-trust-center
  summary_line: SOC 2 Type II, CMMC Level 1, CMMC Level 2 Self-Assessment, NIST 800-171 (SPRS submission)
skill_count: 6
skills:
- name: nominal-compute-graph-with-units
  slug: nominal-compute-graph-with-units
  url: https://artifacts.apis.io/nominal/skills/nominal-compute-graph-with-units.md
- name: nominal-create-and-retrieve-connection
  slug: nominal-create-and-retrieve-connection
  url: https://artifacts.apis.io/nominal/skills/nominal-create-and-retrieve-connection.md
- name: nominal-create-and-retrieve-extractor
  slug: nominal-create-and-retrieve-extractor
  url: https://artifacts.apis.io/nominal/skills/nominal-create-and-retrieve-extractor.md
- name: nominal-record-test-run
  slug: nominal-record-test-run
  url: https://artifacts.apis.io/nominal/skills/nominal-record-test-run.md
- name: nominal-review-test-data
  slug: nominal-review-test-data
  url: https://artifacts.apis.io/nominal/skills/nominal-review-test-data.md
- name: nominal-submit-and-retrieve-compute
  slug: nominal-submit-and-retrieve-compute
  url: https://artifacts.apis.io/nominal/skills/nominal-submit-and-retrieve-compute.md
slug: nominal
tags:
- Company
- Deep Tech
- Test and Measurement
- Hardware
- Aerospace
- Telemetry
- Observability
- Industrial Data
- Data Platform
- SDK
website: https://nominal.io
---
