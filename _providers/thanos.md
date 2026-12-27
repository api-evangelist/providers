---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Thanos Agentic Access
  operation_count: 31
  slug: thanos-agentic-access
  summary_line: 31 operations · 3 acting
api_count: 6
apis:
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: Endpoints for querying currently active alerts.
  name: Thanos Alerts API
  slug: thanos-alerts-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: Block metadata inspection and compaction status endpoints.
  name: Thanos Blocks API
  slug: thanos-blocks-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: Liveness and readiness probes for the Compactor.
  name: Thanos Health API
  slug: thanos-health-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: The Metadata API from Thanos — 3 operation(s) for metadata.
  name: Thanos Metadata API
  slug: thanos-metadata-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: Prometheus metrics for monitoring Compactor performance.
  name: Thanos Metrics API
  slug: thanos-metrics-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: The Query API from Thanos — 2 operation(s) for query.
  name: Thanos Query API
  slug: thanos-query-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: Prometheus Remote Write ingestion endpoint.
  name: Thanos Remote Write API
  slug: thanos-remote-write-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: The Rules API from Thanos — 2 operation(s) for rules.
  name: Thanos Rules API
  slug: thanos-rules-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: The Stores API from Thanos — 1 operation(s) for stores.
  name: Thanos Stores API
  slug: thanos-stores-api
- baseURL: http://localhost:9090
  baseurl_source: declared
  description: The Targets API from Thanos — 1 operation(s) for targets.
  name: Thanos Targets API
  slug: thanos-targets-api
artifact_total: 61
collections:
- collection_type: open
  name: Thanos Compact Alerts API
  slug: open-thanos-alerts-api
- collection_type: open
  name: Thanos Compact Alerts Blocks API
  slug: open-thanos-blocks-api
- collection_type: open
  name: Thanos Compact API
  slug: open-thanos-compact
- collection_type: open
  name: Thanos Compact Alerts Health API
  slug: open-thanos-health-api
- collection_type: open
  name: Thanos Compact Alerts Metadata API
  slug: open-thanos-metadata-api
- collection_type: open
  name: Thanos Compact Alerts Metrics API
  slug: open-thanos-metrics-api
- collection_type: open
  name: Thanos Compact Alerts Query API
  slug: open-thanos-query-api
- collection_type: open
  name: Thanos Receive API
  slug: open-thanos-receive
- collection_type: open
  name: Thanos Compact Alerts Remote Write API
  slug: open-thanos-remote-write-api
- collection_type: open
  name: Thanos Ruler API
  slug: open-thanos-ruler
- collection_type: open
  name: Thanos Compact Alerts Rules API
  slug: open-thanos-rules-api
- collection_type: open
  name: Thanos Sidecar API
  slug: open-thanos-sidecar
- collection_type: open
  name: Thanos Store Gateway API
  slug: open-thanos-store-gateway
- collection_type: open
  name: Thanos Compact Alerts Stores API
  slug: open-thanos-stores-api
- collection_type: open
  name: Thanos Compact Alerts Targets API
  slug: open-thanos-targets-api
common:
- group: commercial
  href: https://artifacts.apis.io/thanos/plans/thanos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thanos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thanos/rate-limits/thanos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thanos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thanos/finops/thanos-finops.yml
  title: ''
  type: FinOps
  url: finops/thanos-finops.yml
- group: other
  href: https://artifacts.apis.io/thanos/capabilities/thanos-capability-edges.yml
  title: Thanos Business Capability Map
  type: CapabilityMap
  url: capabilities/thanos-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thanos/agentic-access/thanos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thanos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thanos/security/thanos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thanos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thanos.io/
- group: design
  href: https://artifacts.apis.io/thanos/json-ld/thanos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thanos-context.jsonld
- group: docs
  href: https://artifacts.apis.io/thanos/json-schema/query-response.json
  title: ''
  type: JSONSchema
  url: json-schema/query-response.json
- group: docs
  href: https://artifacts.apis.io/thanos/json-schema/store-info.json
  title: ''
  type: JSONSchema
  url: json-schema/store-info.json
- group: design
  href: https://artifacts.apis.io/thanos/json-structure/thanos-query-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/thanos-query-structure.json
- group: design
  href: https://artifacts.apis.io/thanos/rules/thanos-rules.yml
  title: ''
  type: SpectralRules
  url: rules/thanos-rules.yml
- group: design
  href: https://artifacts.apis.io/thanos/vocabulary/thanos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thanos-vocabulary.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://thanos.io/tip/thanos/getting-started.md/
- group: docs
  title: ''
  type: Documentation
  url: https://thanos.io/tip/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/thanos-io/thanos
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thanos-io
- group: operate
  title: ''
  type: Community
  url: https://thanos.io/tip/contributing/community.md/
- group: other
  title: ''
  type: Troubleshooting
  url: https://thanos.io/tip/operating/troubleshooting.md/
- group: commercial
  title: ''
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
created: '2025'
description: Open-source, highly available Prometheus setup with long-term storage capabilities that provides a global query view across multiple Prometheus servers.
examples:
- key_count: 2
  name: Thanos Query Get Stores Example
  slug: thanos-query-get-stores-example
- key_count: 2
  name: Thanos Query Instant Query Example
  slug: thanos-query-instant-query-example
- key_count: 2
  name: Thanos Query Range Query Example
  slug: thanos-query-range-query-example
finops:
- has_sources: true
  method: generated
  name: Thanos Finops
  primary_unit: ''
  service_category: Observability
  slug: thanos-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thanos.png
json_schemas:
- name: Thanos Query Response
  property_count: 5
  slug: query-response
- name: Thanos Store Info
  property_count: 7
  slug: store-info
- name: ActiveTarget
  property_count: 9
  slug: thanos-activetarget
- name: Alert
  property_count: 5
  slug: thanos-alert
- name: AlertingRule
  property_count: 12
  slug: thanos-alertingrule
- name: AlertsResponse
  property_count: 2
  slug: thanos-alertsresponse
- name: BlockMeta
  property_count: 5
  slug: thanos-blockmeta
- name: BlocksResponse
  property_count: 2
  slug: thanos-blocksresponse
- name: DroppedTarget
  property_count: 1
  slug: thanos-droppedtarget
- name: ErrorResponse
  property_count: 2
  slug: thanos-errorresponse
- name: LabelsResponse
  property_count: 3
  slug: thanos-labelsresponse
- name: LabelValuesResponse
  property_count: 3
  slug: thanos-labelvaluesresponse
- name: MatrixResult
  property_count: 2
  slug: thanos-matrixresult
- name: QueryResponse
  property_count: 3
  slug: thanos-queryresponse
- name: RecordingRule
  property_count: 8
  slug: thanos-recordingrule
- name: RuleGroup
  property_count: 5
  slug: thanos-rulegroup
- name: RulesResponse
  property_count: 2
  slug: thanos-rulesresponse
- name: ScalarResult
  property_count: 0
  slug: thanos-scalarresult
- name: SeriesResponse
  property_count: 3
  slug: thanos-seriesresponse
- name: StoreInfo
  property_count: 7
  slug: thanos-storeinfo
- name: StoresResponse
  property_count: 2
  slug: thanos-storesresponse
- name: TargetsResponse
  property_count: 2
  slug: thanos-targetsresponse
- name: VectorResult
  property_count: 2
  slug: thanos-vectorresult
json_structures:
- name: Thanos Query Structure
  property_count: 0
  slug: thanos-query-structure
- name: Thanos Structure
  property_count: 0
  slug: thanos-structure
jsonld:
- class_count: 0
  name: Thanos Context
  property_count: 10
  slug: thanos-context
layout: provider
modified: '2026-05-19'
name: Thanos
nav: Providers
network: true
overview: 'Thanos publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Alerts API, Blocks API, Health API, and 7 more. Tagged areas include Metrics, Monitoring, Observability, Prometheus, and Time Series Database.


  The Thanos catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Thanos'' developer surface includes getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Thanos Plans Pricing
  plan_count: 1
  slug: thanos-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Thanos Rate Limits
  slug: thanos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Thanos — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: thanos-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Thanos API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: thanos-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.66
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 59.7
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thanos/thanos-2026-06-20T195209.png
security:
- kind: domain-security
  name: Thanos Domain Security
  slug: thanos-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thanos
tags:
- Metrics
- Monitoring
- Observability
- Prometheus
- Time Series Database
website: https://thanos.io/
---
