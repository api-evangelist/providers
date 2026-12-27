---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: GPU Cloud Agentic Access
  operation_count: 29
  slug: gpucloud-ca-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 1
apis:
- baseURL: https://gpucloud.ca/api
  baseurl_source: declared
  description: The API Keys API from GPU Cloud — 1 operation(s) for api keys.
  name: GPU Cloud API Keys API
  slug: gpucloud-ca-api-keys-api
- baseURL: https://gpucloud.ca/api
  baseurl_source: declared
  description: The Backups API from GPU Cloud — 4 operation(s) for backups.
  name: GPU Cloud Backups API
  slug: gpucloud-ca-backups-api
- baseURL: https://gpucloud.ca/api
  baseurl_source: declared
  description: The Firewall API from GPU Cloud — 1 operation(s) for firewall.
  name: GPU Cloud Firewall API
  slug: gpucloud-ca-firewall-api
- baseURL: https://gpucloud.ca/api
  baseurl_source: declared
  description: The GPU Plans API from GPU Cloud — 3 operation(s) for gpu plans.
  name: GPU Cloud GPU Plans API
  slug: gpucloud-ca-gpu-plans-api
- baseURL: https://gpucloud.ca/api
  baseurl_source: declared
  description: The Metrics API from GPU Cloud — 1 operation(s) for metrics.
  name: GPU Cloud Metrics API
  slug: gpucloud-ca-metrics-api
- baseURL: https://gpucloud.ca/api
  baseurl_source: declared
  description: The Reservations API from GPU Cloud — 3 operation(s) for reservations.
  name: GPU Cloud Reservations API
  slug: gpucloud-ca-reservations-api
- baseURL: https://gpucloud.ca/api
  baseurl_source: declared
  description: The Servers API from GPU Cloud — 4 operation(s) for servers.
  name: GPU Cloud Servers API
  slug: gpucloud-ca-servers-api
- baseURL: https://gpucloud.ca/api
  baseurl_source: declared
  description: The SSH Keys API from GPU Cloud — 1 operation(s) for ssh keys.
  name: GPU Cloud SSH Keys API
  slug: gpucloud-ca-ssh-keys-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/gpucloud-ca/capabilities/gpucloud-ca-capability-edges.yml
  title: GPU Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/gpucloud-ca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gpucloud-ca/agentic-access/gpucloud-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gpucloud-ca-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gpucloud-ca/plans/gpucloud-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gpucloud-ca-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gpucloud-ca/rules/gpucloud-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/gpucloud-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/gpucloud-ca/json-ld/gpucloud-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gpucloud-ca-context.jsonld
- group: design
  href: https://artifacts.apis.io/gpucloud-ca/vocabulary/gpucloud-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gpucloud-ca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gpucloud-ca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gpucloud-ca/data-model/gpucloud-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gpucloud-ca-data-model.yml
- group: design
  href: https://artifacts.apis.io/gpucloud-ca/errors/gpucloud-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gpucloud-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gpucloud-ca/conformance/gpucloud-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gpucloud-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gpucloud-ca/llms/gpucloud-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gpucloud-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/gpucloud-ca/well-known/gpucloud-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gpucloud-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/gpucloud-ca/hosts/gpucloud-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gpucloud-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/gpucloud-ca/vendors/gpucloud-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gpucloud-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gpucloud.ca/fr/legal/terms
- group: start
  title: ''
  type: Sandbox
  url: https://gpucloud.ca/fr/console/ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gpucloud.ca/fr/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://gpucloud.ca/fr/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://gpucloud.ca/fr/guides
- group: company
  title: ''
  type: Blog
  url: https://gpucloud.ca/fr/blog
- group: docs
  title: ''
  type: APIReference
  url: https://gpucloud.ca/fr/developers
- group: auth
  href: https://artifacts.apis.io/gpucloud-ca/authentication/gpucloud-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gpucloud-ca-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gpucloud-ca/security/gpucloud-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gpucloud-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gpucloud.ca/
created: '2026-11-10'
description: GPU Cloud rents NVIDIA GPU servers by the hour (RTX A6000, L40, A100 PCIe, RTX PRO 6000, H100 PCIe, A100 NVLink, H100 NVLink, H100 SXM, H200 SXM, B200, B300) hosted in Canada, 1 to 8 GPUs per server, deployed in minutes and billed in Canadian dollars (CAD). GPU Cloud provides flexible GPU compute resources for AI, ML, rendering, and scientific workloads. Their service includes on-demand scaling, secure data handling, and 24/7 support, targeting developers, enterprises, and research institutions across Canada.
image: https://gpucloud.ca/opengraph-image
json_schemas:
- name: AutoReloadWarning
  property_count: 5
  slug: gpucloud-ca-auto-reload-warning
- name: CreateReservationRequest
  property_count: 12
  slug: gpucloud-ca-create-reservation-request
- name: GpuPlan
  property_count: 14
  slug: gpucloud-ca-gpu-plan
- name: PriceFeed
  property_count: 8
  slug: gpucloud-ca-price-feed
- name: PublicAvailability
  property_count: 3
  slug: gpucloud-ca-public-availability
- name: Reservation
  property_count: 19
  slug: gpucloud-ca-reservation
jsonld:
- class_count: 21
  name: Gpucloud Ca Context
  property_count: 80
  slug: gpucloud-ca-context
layout: provider
modified: '2026-11-10'
name: GPU Cloud
nav: Providers
network: true
overview: 'GPU Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Keys API, Backups API, Firewall API, and 5 more. Tagged areas include Cloud, GPU, Compute, Canada, and Artificial Intelligence.


  The GPU Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GPU Cloud''s developer surface includes sandbox, documentation, engineering blog, API reference, authentication, and 19 more developer resources.'
plans:
- name: GPU Cloud Plans Pricing
  plan_count: 13
  slug: gpucloud-ca-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: GPU Cloud API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 9
  slug: gpucloud-ca-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.7
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gpucloud-ca/gpucloud-ca-2026-12-08T213031.png
security:
- kind: authentication
  name: GPU Cloud Authentication
  slug: gpucloud-ca-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GPU Cloud Domain Security
  slug: gpucloud-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: gpucloud-ca-manage-firewall
  slug: gpucloud-ca-manage-firewall
  url: https://artifacts.apis.io/gpucloud-ca/skills/gpucloud-ca-manage-firewall.md
slug: gpucloud-ca
tags:
- Cloud
- GPU
- Compute
- Canada
- Artificial Intelligence
website: https://gpucloud.ca/
---
