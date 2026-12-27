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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PrijsProfeet Agentic Access
  operation_count: 66
  slug: prijsprofeet-be-agentic-access
  summary_line: 66 operations · 6 acting
api_count: 1
apis:
- baseURL: https://www.prijsprofeet.be/api/v1
  baseurl_source: declared
  description: Realtime supermarket offers across Belgium, the Netherlands and Germany. Host determines country; www.prijsprofeet.nl/api/v1 for NL, www.prijsprofeet.be/api/v1 for BE.
  name: PrijsProfeet API
  slug: prijsprofeet-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/prijsprofeet-be/agentic-access/prijsprofeet-be-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prijsprofeet-be-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/prijsprofeet-be/rules/prijsprofeet-be-rules.yml
  title: ''
  type: Spectral
  url: rules/prijsprofeet-be-rules.yml
- group: design
  href: https://artifacts.apis.io/prijsprofeet-be/json-ld/prijsprofeet-be-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prijsprofeet-be-context.jsonld
- group: design
  href: https://artifacts.apis.io/prijsprofeet-be/vocabulary/prijsprofeet-be-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prijsprofeet-be-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prijsprofeet-be/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prijsprofeet-be/data-model/prijsprofeet-be-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prijsprofeet-be-data-model.yml
- group: design
  href: https://artifacts.apis.io/prijsprofeet-be/errors/prijsprofeet-be-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prijsprofeet-be-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prijsprofeet-be/conformance/prijsprofeet-be-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prijsprofeet-be-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prijsprofeet-be/llms/prijsprofeet-be-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prijsprofeet-be-llms.txt
- group: auth
  href: https://artifacts.apis.io/prijsprofeet-be/well-known/prijsprofeet-be-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prijsprofeet-be-www-security.txt
- group: agent
  href: https://artifacts.apis.io/prijsprofeet-be/well-known/prijsprofeet-be-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prijsprofeet-be-well-known.yml
- group: other
  href: https://artifacts.apis.io/prijsprofeet-be/hosts/prijsprofeet-be-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prijsprofeet-be-hosts.yml
- group: other
  href: https://artifacts.apis.io/prijsprofeet-be/vendors/prijsprofeet-be-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prijsprofeet-be-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.prijsprofeet.nl/docs
- group: auth
  href: https://artifacts.apis.io/prijsprofeet-be/authentication/prijsprofeet-be-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prijsprofeet-be-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prijsprofeet-be/security/prijsprofeet-be-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prijsprofeet-be-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prijsprofeet.be/
- group: docs
  title: ''
  type: Documentation
  url: https://www.prijsprofeet.be/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/PrijsProfeet/supermarkt-api/releases
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prijsprofeet.be/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PrijsProfeet/supermarkt-api
created: '2026-11-21'
description: PrijsProfeet is a Belgian price‑comparison service that aggregates supermarket promotions across Belgium, the Netherlands and Germany. It helps shoppers discover the best deals on groceries, fresh produce, beverages, household items and more. The platform provides a searchable catalogue of offers, price trends, and personalized shopping lists, aiming to simplify budgeting and encourage informed purchasing decisions for consumers.
image: https://www.prijsprofeet.be/static/img/og-image-be.png?v=3
json_schemas:
- name: DealProduct
  property_count: 21
  slug: prijsprofeet-be-deal-product
- name: ForecastResponse
  property_count: 14
  slug: prijsprofeet-be-forecast-response
- name: ProductResponse
  property_count: 41
  slug: prijsprofeet-be-product-response
- name: ReportRequest
  property_count: 9
  slug: prijsprofeet-be-report-request
- name: ReportStatus
  property_count: 9
  slug: prijsprofeet-be-report-status
- name: SearchResponse
  property_count: 11
  slug: prijsprofeet-be-search-response
jsonld:
- class_count: 59
  name: Prijsprofeet Be Context
  property_count: 216
  slug: prijsprofeet-be-context
layout: provider
modified: '2026-11-21'
name: PrijsProfeet
nav: Providers
network: true
overview: 'PrijsProfeet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Price Comparison, Groceries, Belgium, Netherlands, and Germany.


  The PrijsProfeet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PrijsProfeet''s developer surface includes API reference, authentication, documentation, changelog, and 17 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: PrijsProfeet API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: prijsprofeet-be-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.34
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    - germany
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PrijsProfeet Authentication
  slug: prijsprofeet-be-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PrijsProfeet Domain Security
  slug: prijsprofeet-be-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: prijsprofeet-be-match-products-and-compare
  slug: prijsprofeet-be-match-products-and-compare
  url: https://artifacts.apis.io/prijsprofeet-be/skills/prijsprofeet-be-match-products-and-compare.md
- name: prijsprofeet-be-report-data-error
  slug: prijsprofeet-be-report-data-error
  url: https://artifacts.apis.io/prijsprofeet-be/skills/prijsprofeet-be-report-data-error.md
slug: prijsprofeet-be
tags:
- Price Comparison
- Groceries
- Belgium
- Netherlands
- Germany
website: https://prijsprofeet.be/
---
