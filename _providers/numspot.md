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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 172
  human_in_the_loop: 9
  name: Numspot Agentic Access
  operation_count: 325
  slug: numspot-agentic-access
  summary_line: 325 operations · 172 acting · 9 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: API for accessing NumSpot's catalogue of products with pricing information
  name: Numspot Catalogue API
  slug: numspot-catalogue-api
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: IaaS Compute Endpoints
  name: Numspot Compute API
  slug: numspot-compute-api
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: Connectivity Endpoints
  name: Numspot Connectivity API
  slug: numspot-connectivity-api
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: All the endpoints related to Identity and Access Management (aka IAM)
  name: Numspot Identity Access Management API
  slug: numspot-identity-access-management-api
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: API to manage and query inventory resources
  name: Numspot Inventory API
  slug: numspot-inventory-api
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: Kubernetes Endpoints
  name: Numspot Kubernetes API
  slug: numspot-kubernetes-api
- baseURL: https://objectstorage.eu-west-2.numspot.com
  baseurl_source: declared
  description: Object Storage public API
  name: Numspot Object Storage API
  slug: numspot-object-storage-api
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: PostgreSQL Endpoints
  name: Numspot Postgre SQL API
  slug: numspot-postgresql-api
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: Registry Endpoints
  name: Numspot Registry API
  slug: numspot-registry-api
- baseURL: https://api.eu-west-2.numspot.com
  baseurl_source: declared
  description: Secret Endpoints
  name: Numspot Secret API
  slug: numspot-secret-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/numspot/capabilities/numspot-capability-edges.yml
  title: Numspot Business Capability Map
  type: CapabilityMap
  url: capabilities/numspot-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/numspot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/numspot/agentic-access/numspot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/numspot-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/numspot/rules/numspot-rules.yml
  title: ''
  type: Spectral
  url: rules/numspot-rules.yml
- group: design
  href: https://artifacts.apis.io/numspot/json-ld/numspot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/numspot-context.jsonld
- group: design
  href: https://artifacts.apis.io/numspot/vocabulary/numspot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/numspot-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/numspot/data-model/numspot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/numspot-data-model.yml
- group: operate
  href: https://artifacts.apis.io/numspot/changelog/numspot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/numspot-changelog.yml
- group: design
  href: https://artifacts.apis.io/numspot/conventions/numspot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/numspot-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.numspot.com/docs/changelog/
- group: design
  href: https://artifacts.apis.io/numspot/lifecycle/numspot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/numspot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/numspot/errors/numspot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/numspot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/numspot/conformance/numspot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/numspot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/numspot/llms/numspot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/numspot-llms.txt
- group: agent
  href: https://artifacts.apis.io/numspot/well-known/numspot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/numspot-well-known.yml
- group: other
  href: https://artifacts.apis.io/numspot/hosts/numspot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/numspot-hosts.yml
- group: build
  href: https://artifacts.apis.io/numspot/packages/numspot-packages.yml
  title: ''
  type: SDKs
  url: packages/numspot-packages.yml
- group: build
  href: https://artifacts.apis.io/numspot/packages/numspot-packages.yml
  title: ''
  type: Packages
  url: packages/numspot-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://numspot.com/2023/07/03/donnees-personnelles-le-casse-du-siecle/
- group: company
  title: ''
  type: Newsroom
  url: https://numspot.com/en/news/
- group: auth
  href: https://artifacts.apis.io/numspot/authentication/numspot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/numspot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/numspot/security/numspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/numspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://numspot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.numspot.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.numspot.com/docs/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.numspot.com/docs/changelog/
- group: company
  title: ''
  type: Blog
  url: https://numspot.com/ressources/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/numspot
- group: commercial
  title: ''
  type: Pricing
  url: https://numspot.com/en/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.numspot.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://numspot.com/mentions-legales
- group: operate
  title: ''
  type: StatusPage
  url: https://status.numspot.com/
created: '2026-11-24'
description: Numspot is a French sovereign cloud provider (SecNumCloud-oriented) offering a portable and reversible public cloud platform with compute (VMs), networking, block and S3-compatible object storage, VPN connectivity, IAM, and managed services such as Kubernetes, PostgreSQL and a container registry. Its public REST API at api.eu-west-2.numspot.com is published as an OpenAPI 3.1 document, alongside an S3-compatible object storage API, a Terraform provider and a Packer plugin.
image: https://numspot.com/wp-content/uploads/2025/12/Banner-couv.jpg
json_schemas:
- name: Bridge
  property_count: 4
  slug: numspot-bridge
- name: Login Flow
  property_count: 17
  slug: numspot-login-flow
- name: OpenID Connect Discovery Metadata
  property_count: 31
  slug: numspot-oidc-configuration
- name: A Recovery Flow
  property_count: 10
  slug: numspot-recovery-flow
- name: AuthenticationMethod identifies an authentication method
  property_count: 10
  slug: numspot-session
- name: Flow represents a Settings Flow
  property_count: 11
  slug: numspot-settings-flow
jsonld:
- class_count: 120
  name: Numspot Context
  property_count: 172
  slug: numspot-context
layout: provider
modified: '2026-11-24'
name: Numspot
nav: Providers
network: true
overview: 'Numspot publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Catalogue API, Compute API, Connectivity API, and 7 more. Tagged areas include Company, Cloud, Sovereign Cloud, Infrastructure-as-a-Service, and Object Storage.


  The Numspot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Numspot''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 25 more developer resources.'
plans:
- name: Numspot Plans Pricing
  plan_count: 0
  slug: numspot-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Numspot Rate Limits
  slug: numspot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Numspot API Rules
  rule_count: 70
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 16
  slug: numspot-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 48.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.11
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 48.3
    discoverability: 80.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Numspot Authentication
  slug: numspot-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Numspot Domain Security
  slug: numspot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: numspot-provision-vm-with-volume
  slug: numspot-provision-vm-with-volume
  url: https://artifacts.apis.io/numspot/skills/numspot-provision-vm-with-volume.md
slug: numspot
tags:
- Company
- Cloud
- Sovereign Cloud
- Infrastructure-as-a-Service
- Object Storage
- Kubernetes
- France
website: https://numspot.com/
---
