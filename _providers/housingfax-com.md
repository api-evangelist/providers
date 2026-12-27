---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Instant home report on a flat, house or building in Spain, for AI agents and developers.
  name: HOUSINGFAX Agent API
  slug: housingfax-agent-api
- baseURL: https://housingfax.com/api/agent/v1
  baseurl_source: declared
  description: 'Public, unauthenticated API to explain HOUSINGFAX, check coverage, identify a building in Spain and request the report for a person, who accepts the consent text first. Every report is free: the full '
  name: HOUSINGFAX agent API API
  slug: housingfax-agent-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/housingfax-com/rules/housingfax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/housingfax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/housingfax-com/json-ld/housingfax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/housingfax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/housingfax-com/vocabulary/housingfax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/housingfax-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/housingfax-com/conformance/housingfax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/housingfax-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/housingfax-com/data-model/housingfax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/housingfax-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/housingfax-com/errors/housingfax-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/housingfax-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/housingfax-com/llms/housingfax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/housingfax-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/housingfax-com/well-known/housingfax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/housingfax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/housingfax-com/hosts/housingfax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/housingfax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/housingfax-com/vendors/housingfax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/housingfax-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://housingfax.com/es-es/blog
- group: auth
  href: https://artifacts.apis.io/housingfax-com/security/housingfax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/housingfax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://housingfax.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://housingfax.com/.well-known/agent-skills/index.json
created: '2026-11-11'
description: HOUSINGFAX provides free, instant property reports in Spain, offering 22 official checks on building status, risks, and price reference. Users can analyze a property by address or cadastral reference, receiving a PDF report without registration.
image: https://housingfax.com/opengraph-image.png
json_schemas:
- name: CheckCoverageOutput
  property_count: 6
  slug: housingfax-com-check-coverage-output
- name: GetProductsOutput
  property_count: 16
  slug: housingfax-com-get-products-output
- name: ListChecksOutput
  property_count: 6
  slug: housingfax-com-list-checks-output
- name: PurchaseReportOutput
  property_count: 19
  slug: housingfax-com-purchase-report-output
- name: ResolveBuildingOutput
  property_count: 12
  slug: housingfax-com-resolve-building-output
- name: SearchAddressOutput
  property_count: 0
  slug: housingfax-com-search-address-output
jsonld:
- class_count: 10
  name: Housingfax Com Context
  property_count: 61
  slug: housingfax-com-context
layout: provider
modified: '2026-11-11'
name: HOUSINGFAX
nav: Providers
network: true
overview: 'HOUSINGFAX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including agent API API, and 1 more. Tagged areas include Real Estate, Property Reports, and Spain.


  The HOUSINGFAX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HOUSINGFAX''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: HOUSINGFAX API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 1
  slug: housingfax-com-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 8.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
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
  previous_composite: 25.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/housingfax-com/housingfax-com-2026-12-08T215150.png
security:
- kind: domain-security
  name: HOUSINGFAX Domain Security
  slug: housingfax-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: housingfax-com
tags:
- Real Estate
- Property Reports
- Spain
website: https://housingfax.com/
---
