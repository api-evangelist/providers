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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: henosis Agentic Access
  operation_count: 30
  slug: henos-io-agentic-access
  summary_line: 30 operations · 5 acting
api_count: 2
apis:
- description: 'MCP tools that expose the henosis model to AI agents: list and describe types, find and aggregate entities, traverse networks, read observations and documents, list actions and perform them. Runs over'
  name: henosis MCP server
  slug: henosis-mcp-server
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The actions API from henosis, for actions.
  name: henosis Actions API
  slug: henos-io-actions-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The connections API from henosis, for connections.
  name: henosis Connections API
  slug: henos-io-connections-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The documents API from henosis, for documents.
  name: henosis Documents API
  slug: henos-io-documents-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The entities API from henosis, for entities.
  name: henosis Entities API
  slug: henos-io-entities-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The Explorer API from henosis, for explorer.
  name: henosis Explorer API
  slug: henos-io-explorer-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The graph API from henosis, for graph.
  name: henosis Graph API
  slug: henos-io-graph-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The health API from henosis, for health.
  name: henosis Health API
  slug: henos-io-health-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The observations API from henosis, for observations.
  name: henosis Observations API
  slug: henos-io-observations-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The ontology API from henosis, for ontology.
  name: henosis Ontology API
  slug: henos-io-ontology-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The project API from henosis, for project.
  name: henosis Project API
  slug: henos-io-project-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The relationships API from henosis, for relationships.
  name: henosis Relationships API
  slug: henos-io-relationships-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The search API from henosis, for search.
  name: henosis Search API
  slug: henos-io-search-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The select API from henosis, for select.
  name: henosis Select API
  slug: henos-io-select-api
- baseURL: https://oil-gas.try.henos.io
  baseurl_source: declared
  description: The stream API from henosis, for stream.
  name: henosis Stream API
  slug: henos-io-stream-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/henos-io/agentic-access/henos-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/henos-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/henos-io/rules/henos-io-rules.yml
  title: ''
  type: Spectral
  url: rules/henos-io-rules.yml
- group: design
  href: https://artifacts.apis.io/henos-io/json-ld/henos-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/henos-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/henos-io/vocabulary/henos-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/henos-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/henos-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/henos-io/data-model/henos-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/henos-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/henos-io/cli/henos-io-cli.yml
  title: ''
  type: CLI
  url: cli/henos-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/henos-io/changelog/henos-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/henos-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/henos-io/conventions/henos-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/henos-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/henos-io/sandbox/henos-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/henos-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/henos-io/henosis/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/henos-io/security/henos-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/henos-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/henos-io/authentication/henos-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/henos-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/henos-io/lifecycle/henos-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/henos-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/henos-io/errors/henos-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/henos-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/henos-io/conformance/henos-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/henos-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/henos-io/mcp/henos-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/henos-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/henos-io/hosts/henos-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/henos-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/henos-io/integrations/henos-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/henos-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/henos-io/vendors/henos-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/henos-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/henos-io/packages/henos-io-packages.yml
  title: ''
  type: SDKs
  url: packages/henos-io-packages.yml
- group: build
  href: https://artifacts.apis.io/henos-io/packages/henos-io-packages.yml
  title: ''
  type: Packages
  url: packages/henos-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/henos-io/security/henos-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/henos-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.henos.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.henos.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.henos.io/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/henos-io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/henos-io/henosis
- group: start
  title: ''
  type: Sandbox
  url: https://www.henos.io/try
- group: operate
  title: ''
  type: Support
  url: https://github.com/henos-io/henosis/issues
created: '2026-12-25'
description: henosis is an open-source, self-hosted context engine for physical assets (Apache 2.0, Python 3.11+). It compiles a YAML ontology of an operation's assets - identity, location, observations, documents and relationships - and resolves queries against the systems of record at call time (historians, databases, GIS, document stores, work-order systems) without copying data. The same model is served to applications over a REST API, to AI agents as MCP tools, and to people in the henosis canvas workspace, with hosted read-only demos for upstream gas, electricity distribution and an airline fleet.
image: https://henos.io/opengraph-image?04badb571a7e9d89
json_schemas:
- name: ActionBody
  property_count: 2
  slug: henos-io-action-body
- name: DecisionBody
  property_count: 2
  slug: henos-io-decision-body
- name: SearchBody
  property_count: 5
  slug: henos-io-search-body
jsonld:
- class_count: 5
  name: Henos Io Context
  property_count: 15
  slug: henos-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at oil-gas.try.henos.io; 9 tools listed.
  name: henosis MCP server
  slug: henosis-mcp-server
modified: '2026-12-25'
name: henosis
nav: Providers
network: true
overview: 'henosis publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Actions API, Connections API, Documents API, and 12 more. Tagged areas include Company, Asset Management, Digital Twin, Knowledge Graph, and Ontology.


  The henosis catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  henosis'' developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, support, and 23 more developer resources.'
plans:
- name: henosis Plans Pricing
  plan_count: 0
  slug: henos-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: henosis Rate Limits
  slug: henos-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: henosis API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 2
  slug: henos-io-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.72
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 67.4
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: henosis Authentication
  slug: henos-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: henosis Domain Security
  slug: henos-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: henosis Vulnerability Disclosure
  slug: henos-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: ontology-workflow
  slug: henos-io-ontology-workflow
  url: https://artifacts.apis.io/henos-io/skills/henos-io-ontology-workflow.md
- name: setup
  slug: henos-io-setup
  url: https://artifacts.apis.io/henos-io/skills/henos-io-setup.md
- name: visualize
  slug: henos-io-visualize
  url: https://artifacts.apis.io/henos-io/skills/henos-io-visualize.md
slug: henos-io
tags:
- Company
- Asset Management
- Digital Twin
- Knowledge Graph
- Ontology
- MCP
- Open Source
- Industrial Data
- Python
website: https://www.henos.io/
---
