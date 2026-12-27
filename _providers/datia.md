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
    pagination_ratio: false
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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://eco.datia.app
  baseurl_source: declared
  description: The Instruments API from Datia — 1 operation(s) for instruments.
  name: Datia Instruments API
  slug: datia-instruments-api
- baseURL: https://eco.datia.app
  baseurl_source: declared
  description: The Portfolios API from Datia — 2 operation(s) for portfolios.
  name: Datia Portfolios API
  slug: datia-portfolios-api
- baseURL: https://eco.datia.app
  baseurl_source: declared
  description: The Reports API from Datia — 1 operation(s) for reports.
  name: Datia Reports API
  slug: datia-reports-api
- baseURL: https://eco.datia.app
  baseurl_source: declared
  description: The Sustainable Investments API from Datia — 2 operation(s) for sustainable investments.
  name: Datia Sustainable Investments API
  slug: datia-sustainable-investments-api
- baseURL: https://eco.datia.app
  baseurl_source: declared
  description: The Taxonomy API from Datia — 1 operation(s) for taxonomy.
  name: Datia Taxonomy API
  slug: datia-taxonomy-api
- baseURL: https://eco.datia.app
  baseurl_source: declared
  description: The Temperature Score API from Datia — 1 operation(s) for temperature score.
  name: Datia Temperature Score API
  slug: datia-temperature-score-api
artifact_total: 17
common:
- group: commercial
  href: https://artifacts.apis.io/datia/plans/datia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datia-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/datia/rules/datia-rules.yml
  title: ''
  type: Spectral
  url: rules/datia-rules.yml
- group: design
  href: https://artifacts.apis.io/datia/json-ld/datia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datia-context.jsonld
- group: design
  href: https://artifacts.apis.io/datia/vocabulary/datia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datia/data-model/datia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datia-data-model.yml
- group: auth
  href: https://artifacts.apis.io/datia/authentication/datia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datia-authentication.yml
- group: design
  href: https://artifacts.apis.io/datia/conformance/datia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datia/llms/datia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datia-llms.txt
- group: other
  href: https://artifacts.apis.io/datia/hosts/datia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datia-hosts.yml
- group: other
  href: https://artifacts.apis.io/datia/vendors/datia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datia-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.datia.app/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datia.app/docs/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datia.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datia.app/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/datia/security/datia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datia.app/
- group: company
  title: ''
  type: Blog
  url: https://www.datia.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datia.app/pricing
coverage:
  checked: '2026-10-15'
  detail: Docs site is a JavaScript-rendered Next.js app with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.datia.app
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-15'
description: Datia provides a data platform for sustainable finance, offering solutions for ESG, SDGs, stewardship, temperature scoring, and compliance with EU regulations such as SFDR and MiFID II. Their platform enables asset managers, asset owners, wealth advisors, and tech platforms to source data, perform portfolio calculations, and generate ready‑to‑share reports, streamlining sustainable investment processes. Datia is now part of Connect Earth, building a Sustainable Finance OS to help the industry meet ESG goals and regulatory requirements.
json_schemas:
- name: GetPortfoliosResponse
  property_count: 2
  slug: datia-get-portfolios-response
- name: PostInstrumentsInstrumentidResponse
  property_count: 5
  slug: datia-post-instruments-instrumentid-response
- name: PostReportsRequest
  property_count: 6
  slug: datia-post-reports-request
- name: PostSustainableInvestmentsInsightsResponse
  property_count: 1
  slug: datia-post-sustainable-investments-insights-response
- name: PostTaxonomyInsightsResponse
  property_count: 1
  slug: datia-post-taxonomy-insights-response
- name: PostTemperatureScoreInsightsResponse
  property_count: 2
  slug: datia-post-temperature-score-insights-response
jsonld:
- class_count: 15
  name: Datia Context
  property_count: 20
  slug: datia-context
layout: provider
modified: '2026-10-15'
name: Datia
nav: Providers
network: true
overview: 'Datia is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Instruments API, Portfolios API, Reports API, and 3 more. Tagged areas include Sustainable Finance, ESG, Data Platform, and Finance.


  The Datia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Datia''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Datia Plans Pricing
  plan_count: 4
  slug: datia-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Datia API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: datia-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.2
    catalog_earned_first_party: 12.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 28.8
    developer_ergonomics: 41.9
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 30.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/datia/datia-2026-11-03T130313.png
security:
- kind: authentication
  name: Datia Authentication
  slug: datia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Datia Domain Security
  slug: datia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datia
tags:
- Sustainable Finance
- ESG
- Data Platform
- Finance
website: https://www.datia.app/
---
