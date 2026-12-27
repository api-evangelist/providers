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
  - '{''url'': ''https://www.consul.io/'', ''status'': 308, ''note'': ''declared website redirects to https://developer.hashicorp.com/consul — a different registrable domain (consul.io -> hashicorp.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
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
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Consul Connect Agentic Access
  operation_count: 9
  slug: consul-connect-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- description: Consul Connect configuration entries (service-defaults, service-resolver, service-router, service-splitter, service-intentions, mesh, proxy-defaults) that declaratively configure mesh behavior. Config
  name: Consul Connect Configuration Entries
  slug: consul-connect-config-entries
- description: 'Consul Connect supports four gateway types for traffic flowing into and out of the mesh: mesh gateways for cross-datacenter and cross-partition traffic, ingress gateways for North-South entry, termina'
  name: Consul Connect Gateways
  slug: consul-connect-gateways
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Certificate authority management
  name: Consul Connect CA API
  slug: consul-connect-ca-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Service-to-service traffic authorization
  name: Consul Connect Intentions API
  slug: consul-connect-intentions-api
artifact_total: 17
collections:
- collection_type: open
  name: HashiCorp Consul Connect CA API
  slug: open-consul-connect-ca-api
- collection_type: open
  name: HashiCorp Consul Connect CA Intentions API
  slug: open-consul-connect-intentions-api
- collection_type: open
  name: HashiCorp Consul Connect API
  slug: open-consul-connect
common:
- group: commercial
  href: https://artifacts.apis.io/consul-connect/plans/consul-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/consul-connect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/consul-connect/rate-limits/consul-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/consul-connect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/consul-connect/finops/consul-connect-finops.yml
  title: ''
  type: FinOps
  url: finops/consul-connect-finops.yml
- group: other
  href: https://artifacts.apis.io/consul-connect/capabilities/consul-connect-capability-edges.yml
  title: Consul Connect Business Capability Map
  type: CapabilityMap
  url: capabilities/consul-connect-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/hashicorp/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/hashicorp/consul/blob/main/.github/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/consul-connect/agentic-access/consul-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/consul-connect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/consul-connect/security/consul-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consul-connect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/consul-connect/authentication/consul-connect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/consul-connect-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.consul.io/
- group: design
  href: https://artifacts.apis.io/consul-connect/json-ld/consul-connect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/consul-connect-context.jsonld
- group: docs
  href: https://artifacts.apis.io/consul-connect/json-schema/consul-connect-intention-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/consul-connect-intention-schema.json
- group: design
  href: https://artifacts.apis.io/consul-connect/vocabulary/consul-connect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/consul-connect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/consul-connect/rules/consul-connect-rules.yml
  title: ''
  type: SpectralRules
  url: rules/consul-connect-rules.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hashicorp.com/consul/docs/connect
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hashicorp.com/consul/api-docs/connect
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/hashicorp/consul
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashicorp
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/hashicorp/consul/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/hashicorp/consul/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/hashicorp/consul/blob/main/LICENSE
- group: company
  title: ''
  type: Blog
  url: https://www.hashicorp.com/blog/feed.xml
- group: commercial
  href: https://artifacts.apis.io/consul-connect/terms/consul-connect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/consul-connect-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/consul-connect/data-license/consul-connect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/consul-connect-data-license.yml
created: '2025-01-01'
description: Consul Connect is the service mesh subsystem of HashiCorp Consul. Connect provides service identity, mTLS, traffic authorization via intentions, and L7 traffic management through Envoy sidecar proxies. Consul Connect ships with a built-in certificate authority that can also be backed by Vault or external PKI, supports mesh, terminating, ingress, and API gateways, and spans virtual machines, Kubernetes, AWS ECS, AWS Lambda, and Nomad runtimes. Operators interact with Connect through the consul CLI, the HTTP API, configuration entries, and Kubernetes Custom Resource Definitions.
finops:
- has_sources: true
  method: generated
  name: Consul Connect Finops
  primary_unit: ''
  service_category: Service Mesh / Networking
  slug: consul-connect-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/consul-connect.png
json_schemas:
- name: Consul Connect Intention
  property_count: 9
  slug: consul-connect-intention
jsonld:
- class_count: 0
  name: Consul Connect Context
  property_count: 4
  slug: consul-connect-context
layout: provider
modified: '2026-05-19'
name: Consul Connect
nav: Providers
network: true
overview: 'Consul Connect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including CA API, Intentions API, and 2 more. Tagged areas include Consul, Envoy, HashiCorp, Intentions, and Kubernetes.


  The Consul Connect catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Consul Connect''s developer surface includes authentication, documentation, changelog, engineering blog, and 20 more developer resources.'
plans:
- name: Consul Connect Plans Pricing
  plan_count: 3
  slug: consul-connect-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Consul Connect Rate Limits
  slug: consul-connect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Consul Connect — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: consul-connect-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Consul Connect API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: consul-connect-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.09
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.4
    catalog_earned_first_party: 0.0
    catalog_gap: 57.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 51.3
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/consul-connect/consul-connect-2026-06-20T174917.png
security:
- kind: authentication
  name: Consul Connect Authentication
  slug: consul-connect-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Consul Connect Domain Security
  slug: consul-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: consul-connect
tags:
- Consul
- Envoy
- HashiCorp
- Intentions
- Kubernetes
- mTLS
- Service Mesh
- Sidecar
- Zero Trust
website: https://www.consul.io/
---
