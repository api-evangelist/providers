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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: API documentation for Midokura AIsware platform, providing GPU server management and AI workload services.
  name: Midokura AIsware API
  slug: midokura-aisware-api
- description: Midokura service operator API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Midokura service operator API
  slug: service-operator-api
- description: Midokura v25.1.2 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Midokura v25.1.2 API
  slug: v25.1.2-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/midokura/capabilities/midokura-capability-edges.yml
  title: Midokura Business Capability Map
  type: CapabilityMap
  url: capabilities/midokura-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/midokura/rules/midokura-rules.yml
  title: ''
  type: Spectral
  url: rules/midokura-rules.yml
- group: design
  href: https://artifacts.apis.io/midokura/json-ld/midokura-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/midokura-context.jsonld
- group: design
  href: https://artifacts.apis.io/midokura/vocabulary/midokura-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/midokura-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/midokura/data-model/midokura-data-model.yml
  title: ''
  type: DataModel
  url: data-model/midokura-data-model.yml
- group: auth
  href: https://artifacts.apis.io/midokura/authentication/midokura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/midokura-authentication.yml
- group: design
  href: https://artifacts.apis.io/midokura/conformance/midokura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/midokura-conformance.yml
- group: other
  href: https://artifacts.apis.io/midokura/hosts/midokura-hosts.yml
  title: ''
  type: Hosts
  url: hosts/midokura-hosts.yml
- group: other
  href: https://artifacts.apis.io/midokura/vendors/midokura-vendors.yml
  title: ''
  type: Vendors
  url: vendors/midokura-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.midokura.com/docs/v25.1.2/service-operator/AZURE_SSO_SETUP
- group: auth
  href: https://artifacts.apis.io/midokura/security/midokura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midokura-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.midokura.com
- group: company
  title: ''
  type: Blog
  url: https://midokura.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://midokura.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://midokura.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://midokura.com/terms-conditions/
coverage:
  detail: Documentation site provides HTML docs but no machine‑readable API contract was found.
  evidence:
  - status: 200
    url: https://docs.midokura.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Midokura provides high‑performance GPU server solutions for AI, HPC, and deep‑learning workloads, offering genuine Supermicro hardware with efficient cooling, full support from delivery to maintenance, and a range of services including GPU‑as‑a‑Service, consulting, and on‑site assistance. Based in Japan, the company powers businesses and research institutions with cutting‑edge compute resources and a focus on reliability and scalability.
json_schemas:
- name: GetApiAddonsCatalogResponse
  property_count: 5
  slug: midokura-get-api-addons-catalog-response
- name: GetApiClustersClusteridAddonsNameResponse
  property_count: 8
  slug: midokura-get-api-clusters-clusterid-addons-name-response
- name: GetApiClustersClusteridAddonsResponse
  property_count: 8
  slug: midokura-get-api-clusters-clusterid-addons-response
- name: PostApiClustersClusteridAddonsRequest
  property_count: 2
  slug: midokura-post-api-clusters-clusterid-addons-request
- name: PostApiClustersClusteridAddonsResponse
  property_count: 7
  slug: midokura-post-api-clusters-clusterid-addons-response
- name: PostImagePngRequest
  property_count: 2
  slug: midokura-post-image-png-request
- name: PostRequest
  property_count: 2
  slug: midokura-post-request
jsonld:
- class_count: 7
  name: Midokura Context
  property_count: 15
  slug: midokura-context
layout: provider
modified: '2026-11-30'
name: Midokura
nav: Providers
network: true
overview: 'Midokura is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including service operator API, v25.1.2 API, and 1 more. Tagged areas include Company, GPU, Artificial Intelligence, HPC, and Cloud.


  The Midokura catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Midokura''s developer surface includes authentication, getting-started guide, documentation, engineering blog, and 12 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Midokura API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: midokura-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 25.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.18
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.1
    developer_ergonomics: 34.9
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Midokura Authentication
  slug: midokura-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Midokura Domain Security
  slug: midokura-domain-security
  summary_line: TLSv1.3 · DMARC
slug: midokura
tags:
- Company
- GPU
- Artificial Intelligence
- HPC
- Cloud
---
