---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 3
  name: Node-RED Agentic Access
  operation_count: 20
  slug: node-red-agentic-access
  summary_line: 20 operations · 11 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:1880
  baseurl_source: declared
  description: The Auth API from Node-RED — 3 operation(s) for auth.
  name: Node-RED Auth API
  slug: node-red-auth-api
- baseURL: http://localhost:1880
  baseurl_source: declared
  description: The Diagnostics API from Node-RED — 1 operation(s) for diagnostics.
  name: Node-RED Diagnostics API
  slug: node-red-diagnostics-api
- baseURL: http://localhost:1880
  baseurl_source: declared
  description: The Flow API from Node-RED — 2 operation(s) for flow.
  name: Node-RED Flow API
  slug: node-red-flow-api
- baseURL: http://localhost:1880
  baseurl_source: declared
  description: The Flows API from Node-RED — 2 operation(s) for flows.
  name: Node-RED Flows API
  slug: node-red-flows-api
- baseURL: http://localhost:1880
  baseurl_source: declared
  description: The Nodes API from Node-RED — 3 operation(s) for nodes.
  name: Node-RED Nodes API
  slug: node-red-nodes-api
- baseURL: http://localhost:1880
  baseurl_source: declared
  description: The Settings API from Node-RED — 1 operation(s) for settings.
  name: Node-RED Settings API
  slug: node-red-settings-api
artifact_total: 22
collections:
- collection_type: open
  name: Node-RED Admin API
  slug: open-node-red-admin
- collection_type: open
  name: Node-RED Admin Auth API
  slug: open-node-red-auth-api
- collection_type: open
  name: Node-RED Admin Auth Diagnostics API
  slug: open-node-red-diagnostics-api
- collection_type: open
  name: Node-RED Admin Auth Flow API
  slug: open-node-red-flow-api
- collection_type: open
  name: Node-RED Admin Auth Flows API
  slug: open-node-red-flows-api
- collection_type: open
  name: Node-RED Admin Auth Nodes API
  slug: open-node-red-nodes-api
- collection_type: open
  name: Node-RED Admin Auth Settings API
  slug: open-node-red-settings-api
common:
- group: commercial
  href: https://artifacts.apis.io/node-red/plans/node-red-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/node-red-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/node-red/rate-limits/node-red-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/node-red-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/node-red/finops/node-red-finops.yml
  title: ''
  type: FinOps
  url: finops/node-red-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/node-red/node-red/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/node-red/node-red/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/node-red/node-red/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/node-red/node-red/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/node-red/node-red/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/node-red/node-red/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/node-red/agentic-access/node-red-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/node-red-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/node-red/security/node-red-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/node-red-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/node-red/authentication/node-red-authentication.yml
  title: ''
  type: Authentication
  url: authentication/node-red-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nodered.org
- group: docs
  title: ''
  type: Documentation
  url: https://nodered.org/docs/
- group: docs
  title: ''
  type: API Documentation
  url: https://nodered.org/docs/api/admin/methods/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/node-red/refs/heads/main/openapi/node-red-admin-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/node-red/refs/heads/main/json-schema/node-red-flow-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/node-red/refs/heads/main/json-ld/node-red-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://nodered.org/feed.xml
- group: commercial
  href: https://artifacts.apis.io/node-red/terms/node-red-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/node-red-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/node-red/data-license/node-red-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/node-red-data-license.yml
created: '2026-03-27'
description: Node-RED is an open source flow-based programming tool for wiring together hardware devices, APIs, and online services. The runtime exposes an Admin HTTP API used by the Node-RED Editor and the command-line admin tool to manage flows, nodes, settings, diagnostics, and authentication.
finops:
- has_sources: false
  method: generated
  name: Node-RED Finops
  primary_unit: request
  service_category: API
  slug: node-red-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/node-red.png
json_schemas:
- name: Node-RED Flow
  property_count: 11
  slug: node-red-flow
jsonld:
- class_count: 9
  name: Node Red Context
  property_count: 0
  slug: node-red-context
layout: provider
modified: '2026-05-19'
name: Node-RED
nav: Providers
network: true
overview: 'Node-RED publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Diagnostics API, Flow API, and 3 more. Tagged areas include Self-Hosted, Workflow Automation, Flow-Based Programming, and IoT.


  The Node-RED catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Node-RED''s developer surface includes authentication, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Node-RED Plans Pricing
  plan_count: 3
  slug: node-red-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Node-RED Rate Limits
  slug: node-red-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Node-RED — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: node-red-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: base
      contribution: 6.54
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.7
    catalog_earned_first_party: 0.0
    catalog_gap: 65.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 61.6
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/node-red/node-red-2026-06-20T190350.png
security:
- kind: authentication
  name: Node-RED Authentication
  slug: node-red-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Node-RED Domain Security
  slug: node-red-domain-security
  summary_line: TLSv1.3 · DMARC
slug: node-red
tags:
- Self-Hosted
- Workflow Automation
- Flow-Based Programming
- IoT
website: https://nodered.org
---
