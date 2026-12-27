---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://registry.opennodes.io
  baseurl_source: declared
  description: 'The ONP-3 Registry & Discovery API served by the reference OpenNodes registry: register and verify inference nodes, search offerings, get node and offering detail with observations, estimate the cost '
  name: OpenNodes Registry API
  slug: opennodes-registry-api
- description: The hosted OpenNodes registry is itself a stateless streamable-HTTP MCP server exposing read-only tools to recommend a node and model for a task, search offerings, get offering and node detail, estima
  name: OpenNodes MCP Server
  slug: opennodes-mcp-server
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/opennodes-io/rate-limits/opennodes-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opennodes-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opennodes-io/plans/opennodes-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opennodes-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opennodes-io/rules/opennodes-io-rules.yml
  title: ''
  type: Spectral
  url: rules/opennodes-io-rules.yml
- group: design
  href: https://artifacts.apis.io/opennodes-io/json-ld/opennodes-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opennodes-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/opennodes-io/vocabulary/opennodes-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opennodes-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opennodes-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opennodes-io/data-model/opennodes-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opennodes-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/opennodes-io/cli/opennodes-io-cli.yml
  title: ''
  type: CLI
  url: cli/opennodes-io-cli.yml
- group: design
  href: https://artifacts.apis.io/opennodes-io/conventions/opennodes-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opennodes-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/opennodes-io/opennodes/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/opennodes-io/lifecycle/opennodes-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opennodes-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opennodes-io/errors/opennodes-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opennodes-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opennodes-io/conformance/opennodes-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opennodes-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/opennodes-io/mcp/opennodes-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opennodes-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opennodes-io/mcp/opennodes-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opennodes-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/opennodes-io/well-known/opennodes-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opennodes-io-security.txt
- group: agent
  href: https://artifacts.apis.io/opennodes-io/well-known/opennodes-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opennodes-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/opennodes-io/hosts/opennodes-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opennodes-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/opennodes-io/integrations/opennodes-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opennodes-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opennodes-io/vendors/opennodes-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opennodes-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/opennodes-io/packages/opennodes-io-packages.yml
  title: ''
  type: SDKs
  url: packages/opennodes-io-packages.yml
- group: build
  href: https://artifacts.apis.io/opennodes-io/packages/opennodes-io-packages.yml
  title: ''
  type: Packages
  url: packages/opennodes-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://opennodes.io/
- group: auth
  href: https://artifacts.apis.io/opennodes-io/security/opennodes-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opennodes-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opennodes-io/security/opennodes-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opennodes-io-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opennodes-io
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/opennodes-io/opennodes/blob/main/spec/ONP-3-registry.md
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/opennodes-io/opennodes
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/opennodes-io/opennodes/tree/main/spec
- group: build
  title: ''
  type: Integrations
  url: https://opennodes.io/integrations
- group: start
  title: ''
  type: Portal
  url: https://registry.opennodes.io/
- group: company
  title: ''
  type: About
  url: https://opennodes.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opennodes.io/about
- group: operate
  title: ''
  type: Support
  url: https://github.com/opennodes-io/opennodes/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/opennodes-io/opennodes/blob/main/spec/CHANGES.md
- group: operate
  title: ''
  type: Releases
  url: https://github.com/opennodes-io/surge/releases
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opennodes.io/about
- group: other
  title: ''
  type: DataResidency
  url: https://opennodes.io/about
created: '2026-12-25'
description: OpenNodes is an independent open-source project that runs an open registry of AI inference endpoints, from self-hosted Ollama machines to sovereign EU clouds. It defines the OpenNodes Protocol (ONP, CC-BY-4.0) with a reference implementation (Apache-2.0), and hosts a reference registry at registry.opennodes.io whose /v0 Registry & Discovery API and remote MCP server let agents search offerings, get recommendations, pre-price inference chains, and look up where models run and the residency commitments that cover them. The registry checks what each node really serves (model identity, working context window, latency, server location) and never sits in the prompt data path.
image: https://opennodes.io/media/og-card.png
json_schemas:
- name: GetV0ExportResponse
  property_count: 3
  slug: opennodes-io-get-v0-export-response
- name: GetV0NodesIdResponse
  property_count: 2
  slug: opennodes-io-get-v0-nodes-id-response
- name: PostV0AdminVendorsVendorResponse
  property_count: 2
  slug: opennodes-io-post-v0-admin-vendors-vendor-response
- name: PostV0EstimateRequest
  property_count: 1
  slug: opennodes-io-post-v0-estimate-request
- name: PostV0EstimateResponse
  property_count: 2
  slug: opennodes-io-post-v0-estimate-response
- name: PostV0FingerprintsCaptureEndpointRequest
  property_count: 4
  slug: opennodes-io-post-v0-fingerprints-capture-endpoint-request
jsonld:
- class_count: 20
  name: Opennodes Io Context
  property_count: 24
  slug: opennodes-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at registry.opennodes.io; 7 tools listed.
  name: OpenNodes MCP server
  slug: opennodes-mcp-server
modified: '2026-12-25'
name: OpenNodes
nav: Providers
network: true
overview: 'OpenNodes is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Registry API, and 1 more. Tagged areas include Company, Artificial Intelligence, Inference, MCP, and Registry.


  The OpenNodes catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenNodes'' developer surface includes CLI, API reference, documentation, developer portal, support, changelog, and 32 more developer resources.'
plans:
- name: OpenNodes Plans Pricing
  plan_count: 1
  slug: opennodes-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: OpenNodes Rate Limits
  slug: opennodes-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: OpenNodes API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: opennodes-io-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 38.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 48.3
    discoverability: 78.3
    operational_transparency: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenNodes Domain Security
  slug: opennodes-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OpenNodes Vulnerability Disclosure
  slug: opennodes-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: find-and-price-inference
  slug: opennodes-io-find-and-price-inference
  url: https://artifacts.apis.io/opennodes-io/skills/opennodes-io-find-and-price-inference.md
slug: opennodes-io
tags:
- Company
- Artificial Intelligence
- Inference
- MCP
- Registry
- Open Source
- Data Residency
- Discovery
website: https://opennodes.io/
---
