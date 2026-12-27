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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Ranomics Agentic Access
  operation_count: 8
  slug: ranomics-com-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://tools.ranomics.com/api/v1
  baseurl_source: declared
  description: Create, poll, and retrieve results for an experiment.
  name: Ranomics Experiments API
  slug: ranomics-com-experiments-api
- baseURL: https://tools.ranomics.com/api/v1
  baseurl_source: declared
  description: Quote retrieval and confirmation.
  name: Ranomics Quotes API
  slug: ranomics-com-quotes-api
- baseURL: https://tools.ranomics.com/api/v1
  baseurl_source: declared
  description: Calibrated antigen catalogue. Empty during the alpha.
  name: Ranomics Targets API
  slug: ranomics-com-targets-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/ranomics-com/capabilities/ranomics-com-capability-edges.yml
  title: Ranomics Business Capability Map
  type: CapabilityMap
  url: capabilities/ranomics-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ranomics-com/agentic-access/ranomics-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ranomics-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ranomics-com/rules/ranomics-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ranomics-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ranomics-com/json-ld/ranomics-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ranomics-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ranomics-com/vocabulary/ranomics-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ranomics-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ranomics-com/data-model/ranomics-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ranomics-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ranomics-com/conventions/ranomics-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ranomics-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ranomics-com/conventions/ranomics-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ranomics-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ranomics-com/authentication/ranomics-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ranomics-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ranomics-com/errors/ranomics-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ranomics-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ranomics-com/conformance/ranomics-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ranomics-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ranomics-com/llms/ranomics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ranomics-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ranomics-com/well-known/ranomics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ranomics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ranomics-com/hosts/ranomics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ranomics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ranomics-com/vendors/ranomics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ranomics-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://tools.ranomics.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ranomics
- group: auth
  href: https://artifacts.apis.io/ranomics-com/security/ranomics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ranomics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ranomics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.ranomics.com/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ranomics.com/biotechnology-services
- group: operate
  title: ''
  type: Support
  url: https://www.ranomics.com/ranomics-contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ranomics.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ranomics.com/terms-of-service
created: '2026-11-22'
description: Ranomics is a Toronto‑based contract research organization (CRO) offering protein and cell engineering services. It provides an API‑driven wet‑lab platform for tasks such as epitope scouting, developability assessment, de novo binder design, and deep‑mutational scanning. The platform includes tools like RFdiffusion, BindCraft, AlphaFold2, and ProteinMPNN, with pricing plans for compute and prepaid wallets. Ranomics aims to accelerate biotech research through AI‑enhanced design and rapid prototyping.
image: https://www.ranomics.com/images/og-default.webp
json_schemas:
- name: CostEstimateRequest
  property_count: 5
  slug: ranomics-com-cost-estimate-request
- name: CostEstimate
  property_count: 8
  slug: ranomics-com-cost-estimate
- name: CreateExperimentRequest
  property_count: 3
  slug: ranomics-com-create-experiment-request
- name: Experiment
  property_count: 10
  slug: ranomics-com-experiment
- name: Quote
  property_count: 9
  slug: ranomics-com-quote
- name: Results
  property_count: 6
  slug: ranomics-com-results
jsonld:
- class_count: 16
  name: Ranomics Com Context
  property_count: 53
  slug: ranomics-com-context
layout: provider
modified: '2026-11-22'
name: Ranomics
nav: Providers
network: true
overview: 'Ranomics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Experiments API, Quotes API, and Targets API. Tagged areas include Biotechnology, CRO, Protein Engineering, Cell Engineering, and Artificial Intelligence.


  The Ranomics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ranomics'' developer surface includes authentication, pricing, API reference, getting-started guide, support, and 19 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Ranomics API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 1
  slug: ranomics-com-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ranomics Authentication
  slug: ranomics-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ranomics Domain Security
  slug: ranomics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ranomics-com
tags:
- Biotechnology
- CRO
- Protein Engineering
- Cell Engineering
- Artificial Intelligence
website: https://ranomics.com/
---
