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
  - '{''url'': ''https://www.consul.io'', ''status'': 308, ''note'': ''declared website redirects to https://developer.hashicorp.com/consul — a different registrable domain (consul.io -> hashicorp.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: HashiCorp Consul Agentic Access
  operation_count: 58
  slug: consul-agentic-access
  summary_line: 58 operations · 25 acting
api_count: 1
apis:
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Access Control List management
  name: HashiCorp Consul ACL API
  slug: consul-acl-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Interact with the local Consul agent
  name: HashiCorp Consul Agent API
  slug: consul-agent-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Register and query services and nodes
  name: HashiCorp Consul Catalog API
  slug: consul-catalog-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Centralized configuration entries
  name: HashiCorp Consul Config Entries API
  slug: consul-config-entries-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Service mesh / Connect CA and intentions
  name: HashiCorp Consul Connect API
  slug: consul-connect-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Network coordinate information
  name: HashiCorp Consul Coordinates API
  slug: consul-coordinates-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Fire and list custom user events
  name: HashiCorp Consul Events API
  slug: consul-events-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Query health check information
  name: HashiCorp Consul Health API
  slug: consul-health-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Key/Value store operations
  name: HashiCorp Consul KV Store API
  slug: consul-kv-store-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Cluster operator endpoints
  name: HashiCorp Consul Operator API
  slug: consul-operator-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Session management for distributed locking
  name: HashiCorp Consul Sessions API
  slug: consul-sessions-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Snapshot and restore operations
  name: HashiCorp Consul Snapshot API
  slug: consul-snapshot-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Cluster status information
  name: HashiCorp Consul Status API
  slug: consul-status-api
- baseURL: http://localhost:8500/v1
  baseurl_source: declared
  description: Atomic key/value transactions
  name: HashiCorp Consul Transaction API
  slug: consul-transaction-api
artifact_total: 40
collections:
- collection_type: open
  name: HashiCorp Consul HTTP ACL API
  slug: open-consul-acl-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Agent API
  slug: open-consul-agent-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Catalog API
  slug: open-consul-catalog-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Config Entries API
  slug: open-consul-config-entries-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Connect API
  slug: open-consul-connect-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Coordinates API
  slug: open-consul-coordinates-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Events API
  slug: open-consul-events-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Health API
  slug: open-consul-health-api
- collection_type: open
  name: HashiCorp Consul HTTP API
  slug: open-consul-http-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL KV Store API
  slug: open-consul-kv-store-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Operator API
  slug: open-consul-operator-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Sessions API
  slug: open-consul-sessions-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Snapshot API
  slug: open-consul-snapshot-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Status API
  slug: open-consul-status-api
- collection_type: open
  name: HashiCorp Consul HTTP ACL Transaction API
  slug: open-consul-transaction-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/hashicorp-consul/overview
- group: commercial
  href: https://artifacts.apis.io/consul/plans/consul-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/consul-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/consul/rate-limits/consul-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/consul-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/consul/finops/consul-finops.yml
  title: ''
  type: FinOps
  url: finops/consul-finops.yml
- group: other
  href: https://artifacts.apis.io/consul/capabilities/consul-capability-edges.yml
  title: HashiCorp Consul Business Capability Map
  type: CapabilityMap
  url: capabilities/consul-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/hashicorp/consul/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/hashicorp/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/hashicorp/consul/blob/main/.github/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/consul/agentic-access/consul-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/consul-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/consul/security/consul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consul-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/consul/authentication/consul-authentication.yml
  title: ''
  type: Authentication
  url: authentication/consul-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.consul.io
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hashicorp.com/consul
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hashicorp.com/consul/tutorials/get-started-vms
- group: learn
  title: ''
  type: Tutorials
  url: https://developer.hashicorp.com/consul/tutorials
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashicorp
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/hashicorp/consul
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/hashicorp/consul/releases
- group: company
  title: ''
  type: Blog
  url: https://www.hashicorp.com/blog/products/consul
- group: operate
  title: ''
  type: Community
  url: https://discuss.hashicorp.com/c/consul
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HashiCorp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hashicorp.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hashicorp.com/privacy
- group: design
  href: https://artifacts.apis.io/consul/json-ld/consul-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/consul-context.jsonld
- group: docs
  href: https://artifacts.apis.io/consul/json-schema/consul-service-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/consul-service-schema.json
- group: docs
  href: https://artifacts.apis.io/consul/json-schema/consul-kv-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/consul-kv-schema.json
- group: design
  href: https://artifacts.apis.io/consul/rules/consul-rules.yml
  title: ''
  type: Spectral
  url: rules/consul-rules.yml
- group: commercial
  href: https://artifacts.apis.io/consul/terms/consul-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/consul-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/consul/privacy/consul-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/consul-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/consul/data-license/consul-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/consul-data-license.yml
created: '2024-01-01'
description: HashiCorp Consul is a distributed, highly available service-networking control plane that automates network configuration, discovers services, enables secure service-to-service communication, and exposes a strongly consistent key/value store. The Consul HTTP API is a REST + JSON service exposed by every Consul agent and server at /v1, gated by the X-Consul-Token header (apiKey) and ACL policies, supporting blocking queries via X-Consul-Index for streaming-style change detection.
finops:
- has_sources: false
  method: generated
  name: HashiCorp Consul Finops
  primary_unit: request
  service_category: API
  slug: consul-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/consul.png
json_schemas:
- name: Consul KV Pair
  property_count: 9
  slug: consul-kv
- name: Consul Service Definition
  property_count: 16
  slug: consul-service
jsonld:
- class_count: 0
  name: Consul Context
  property_count: 6
  slug: consul-context
layout: provider
modified: '2026-05-19'
name: HashiCorp Consul
nav: Providers
network: true
overview: 'HashiCorp Consul publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including ACL API, Agent API, Catalog API, and 11 more. Tagged areas include ACL, Configuration, Health Checks, Key-Value Store, and Multi-Datacenter.


  The HashiCorp Consul catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  HashiCorp Consul''s developer surface includes authentication, documentation, getting-started guide, changelog, engineering blog, and 25 more developer resources.'
plans:
- name: HashiCorp Consul Plans Pricing
  plan_count: 3
  slug: consul-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: HashiCorp Consul Rate Limits
  slug: consul-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: HashiCorp Consul — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: consul-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: HashiCorp Consul API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 3
  slug: consul-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 12.1
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/consul/consul-2026-06-20T174916.png
security:
- kind: authentication
  name: HashiCorp Consul Authentication
  slug: consul-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HashiCorp Consul Domain Security
  slug: consul-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: consul
tags:
- ACL
- Configuration
- Health Checks
- Key-Value Store
- Multi-Datacenter
- Open Source
- Service Discovery
- Service Mesh
website: https://www.consul.io
---
