---
access_model:
  confidence: high
  label: Free · Open public API · No registration
  onboarding: unknown
  pricing: free
  public: true
  source:
  - documentation
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenPrescribing Agentic Access
  operation_count: 19
  slug: openprescribing-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: Reference-data lookups for the prescribing dataset — search BNF sections, chemicals and presentations by name or code; look up NHS organisations (Sub-ICB Location or practice) by code or name; retriev
  name: OpenPrescribing Information API
  slug: openprescribing-information-api
- baseURL: https://openprescribing.net/api/1.0
  baseurl_source: declared
  description: Standardised NHS prescribing-quality and safety measures (numerators, denominators and calculated values) at national, Regional Team, ICB, Sub-ICB Location, PCN and practice level. These endpoints pow
  name: OpenPrescribing Measures API
  slug: openprescribing-measures-api
- baseURL: https://openprescribing.net/api/1.0
  baseurl_source: declared
  description: BNF code, organisation code and organisation-location reference lookups.
  name: OpenPrescribing Reference API
  slug: openprescribing-reference-api
- baseURL: https://openprescribing.net/api/1.0
  baseurl_source: declared
  description: Retrieve total prescribing spending, quantity and items across the last five years of the English Prescribing Dataset — by BNF code (section, chemical or presentation) and by NHS organisation (practic
  name: OpenPrescribing Spending API
  slug: openprescribing-spending-api
- baseURL: https://openprescribing.net/api/1.0
  baseurl_source: declared
  description: Drug-tariff prices and price-per-unit / ghost-generic savings data.
  name: OpenPrescribing Tariff API
  slug: openprescribing-tariff-api
artifact_total: 13
collections:
- collection_type: open
  name: OpenPrescribing API
  slug: open-openprescribing
common:
- group: design
  href: https://artifacts.apis.io/openprescribing/rules/openprescribing-rules.yml
  title: ''
  type: Spectral
  url: rules/openprescribing-rules.yml
- group: design
  href: https://artifacts.apis.io/openprescribing/json-ld/openprescribing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openprescribing-context.jsonld
- group: design
  href: https://artifacts.apis.io/openprescribing/vocabulary/openprescribing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openprescribing-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/openprescribing/lifecycle/openprescribing-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/openprescribing-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/openprescribing/hosts/openprescribing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openprescribing-hosts.yml
- group: other
  href: https://artifacts.apis.io/openprescribing/vendors/openprescribing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openprescribing-vendors.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bennettoxford/openprescribing/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bennettoxford/openprescribing/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/bennettoxford/openprescribing/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/openprescribing/agentic-access/openprescribing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openprescribing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openprescribing/security/openprescribing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openprescribing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openprescribing.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openprescribing.net/api/
- group: docs
  title: ''
  type: Documentation
  url: https://openprescribing.net/api/
- group: docs
  title: ''
  type: APIReference
  url: https://openprescribing.net/api/
- group: company
  title: ''
  type: About
  url: https://openprescribing.net/about/
- group: operate
  title: ''
  type: Support
  url: https://openprescribing.net/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bennettoxford
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/bennettoxford/openprescribing
- group: company
  title: ''
  type: Blog
  url: https://www.bennett.ox.ac.uk/openprescribing/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://openprescribing.net/api/
- group: docs
  href: https://artifacts.apis.io/openprescribing/openapi/_original/openprescribing-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/openprescribing-openapi.yml
- group: design
  href: https://artifacts.apis.io/openprescribing/conventions/openprescribing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openprescribing-conventions.yml
- group: design
  href: https://artifacts.apis.io/openprescribing/errors/openprescribing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openprescribing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openprescribing/data-model/openprescribing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openprescribing-data-model.yml
- group: design
  href: https://artifacts.apis.io/openprescribing/lifecycle/openprescribing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openprescribing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openprescribing/conformance/openprescribing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openprescribing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openprescribing/well-known/openprescribing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openprescribing-well-known.yml
- group: agent
  href: https://artifacts.apis.io/openprescribing/mcp/openprescribing-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/openprescribing-mcp.yml
- group: other
  href: https://artifacts.apis.io/openprescribing/overlays/openprescribing-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openprescribing-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/openprescribing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-24'
description: OpenPrescribing.net is an open-data service built and operated by the Bennett Institute for Applied Data Science at the University of Oxford. It turns the English Prescribing Dataset published monthly by the NHS Business Services Authority into public dashboards, prescribing-safety measures, and a free RESTful API covering primary-care GP prescribing across England. The API exposes spending, quantity and item counts by BNF code and by NHS organisation (practice, PCN, Sub-ICB Location, ICB, Regional Team), standardised prescribing measures, drug-tariff and price-per-unit data, and organisation reference/boundary lookups, all returned as JSON, CSV or GeoJSON. Home market is the United Kingdom (England prescribing data). It is an independent academic analytics platform layered on NHS open data, not an NHS FHIR clinical system; there is no OAuth, no SMART-on-FHIR, and currently no registration or API key is required.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
jsonld:
- class_count: 4
  name: Openprescribing Context
  property_count: 20
  slug: openprescribing-context
layout: provider
modified: '2026-09-16'
name: OpenPrescribing
nav: Providers
network: true
overview: 'OpenPrescribing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Measures API, Reference API, Spending API, and 2 more. Tagged areas include Healthcare, United Kingdom, NHS, Prescribing, and Pharmacy.


  The OpenPrescribing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenPrescribing''s developer surface includes documentation, API reference, support, engineering blog, getting-started guide, and 26 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: OpenPrescribing API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: openprescribing-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: -1.01
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 35.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 57.6
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  open_source:
    applies: true
    score: 25.0
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/openprescribing/openprescribing-2026-08-07T190634.png
security:
- kind: authentication
  name: OpenPrescribing Authentication
  slug: openprescribing-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: OpenPrescribing Domain Security
  slug: openprescribing-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: analyse-prescribing-spending-for-a-drug
  slug: openprescribing-analyse-drug-spending
  url: https://artifacts.apis.io/openprescribing/skills/openprescribing-analyse-drug-spending.md
- name: compare-prescribing-quality-measures-across-organisations
  slug: openprescribing-compare-measures
  url: https://artifacts.apis.io/openprescribing/skills/openprescribing-compare-measures.md
slug: openprescribing
tags:
- Healthcare
- United Kingdom
- NHS
- Prescribing
- Pharmacy
- Open Data
- Primary Care
- Public Health
- Analytics
website: https://openprescribing.net/
---
