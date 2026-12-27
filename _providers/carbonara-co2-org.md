---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Carbonara CO2 Agentic Access
  operation_count: 8
  slug: carbonara-co2-org-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://sootcase.org
  baseurl_source: declared
  description: The Calculate API from Carbonara CO2 — 2 operation(s) for calculate.
  name: Carbonara CO2 Calculate API
  slug: carbonara-co2-org-calculate-api
- baseURL: https://sootcase.org
  baseurl_source: declared
  description: The Factors API from Carbonara CO2 — 1 operation(s) for factors.
  name: Carbonara CO2 Factors API
  slug: carbonara-co2-org-factors-api
- baseURL: https://sootcase.org
  baseurl_source: declared
  conformant_ops: 1
  description: The Healthz API from Carbonara CO2 — 1 operation(s) for healthz.
  name: Carbonara CO2 Healthz API
  slug: carbonara-co2-org-healthz-api
- baseURL: https://sootcase.org
  baseurl_source: declared
  description: The Places API from Carbonara CO2 — 1 operation(s) for places.
  name: Carbonara CO2 Places API
  slug: carbonara-co2-org-places-api
- baseURL: https://sootcase.org
  baseurl_source: declared
  description: The Recommend API from Carbonara CO2 — 1 operation(s) for recommend.
  name: Carbonara CO2 Recommend API
  slug: carbonara-co2-org-recommend-api
- baseURL: https://sootcase.org
  baseurl_source: declared
  description: The Report API from Carbonara CO2 — 1 operation(s) for report.
  name: Carbonara CO2 Report API
  slug: carbonara-co2-org-report-api
- baseURL: https://sootcase.org
  baseurl_source: declared
  description: The Scenario API from Carbonara CO2 — 1 operation(s) for scenario.
  name: Carbonara CO2 Scenario API
  slug: carbonara-co2-org-scenario-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/carbonara-co2-org/capabilities/carbonara-co2-org-capability-edges.yml
  title: Carbonara CO2 Business Capability Map
  type: CapabilityMap
  url: capabilities/carbonara-co2-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/carbonara-co2-org/agentic-access/carbonara-co2-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carbonara-co2-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/carbonara-co2-org/rules/carbonara-co2-org-rules.yml
  title: ''
  type: Spectral
  url: rules/carbonara-co2-org-rules.yml
- group: design
  href: https://artifacts.apis.io/carbonara-co2-org/json-ld/carbonara-co2-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carbonara-co2-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/carbonara-co2-org/vocabulary/carbonara-co2-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carbonara-co2-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/carbonara-co2-org/data-model/carbonara-co2-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carbonara-co2-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/carbonara-co2-org/errors/carbonara-co2-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carbonara-co2-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carbonara-co2-org/conformance/carbonara-co2-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carbonara-co2-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/carbonara-co2-org/hosts/carbonara-co2-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbonara-co2-org-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sootcase.org/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://sootcase.org/guides
- group: auth
  href: https://artifacts.apis.io/carbonara-co2-org/security/carbonara-co2-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbonara-co2-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carbonara-co2.org/
- group: other
  href: https://artifacts.apis.io/carbonara-co2-org/privacy/carbonara-co2-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbonara-co2-org-privacy-policy.yml
created: '2026-11-03'
description: Carbonara CO2 provides an open-source platform for developers to assess and reduce the carbon emissions of their software. By integrating with code editors and CI pipelines, it measures energy consumption, estimates CO2 output, and offers actionable recommendations. The project is backed by Climate+Tech Think‑Tank and aims to promote sustainable software development practices across the industry.
image: https://sootcase.org/og.png
json_schemas:
- name: Dataset
  property_count: 18
  slug: carbonara-co2-org-dataset
- name: Place
  property_count: 10
  slug: carbonara-co2-org-place
- name: RecommendResult
  property_count: 14
  slug: carbonara-co2-org-recommend-result
- name: RecommendSettings
  property_count: 16
  slug: carbonara-co2-org-recommend-settings
- name: Report
  property_count: 17
  slug: carbonara-co2-org-report
- name: Result
  property_count: 16
  slug: carbonara-co2-org-result
- name: Shipment
  property_count: 9
  slug: carbonara-co2-org-shipment
jsonld:
- class_count: 25
  name: Carbonara Co2 Org Context
  property_count: 143
  slug: carbonara-co2-org-context
layout: provider
modified: '2026-11-03'
name: Carbonara CO2
nav: Providers
network: true
overview: 'Carbonara CO2 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Calculate API, Factors API, Healthz API, and 4 more. Tagged areas include Company, Sustainability, Open Source, Climate Tech, and Software.


  The Carbonara CO2 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Carbonara CO2''s developer surface includes documentation and 13 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Carbonara CO2 API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: carbonara-co2-org-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.24
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Carbonara CO2 Domain Security
  slug: carbonara-co2-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: carbonara-co2-org
tags:
- Company
- Sustainability
- Open Source
- Climate Tech
- Software
website: https://carbonara-co2.org/
---
