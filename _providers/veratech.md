---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/veratech/rate-limits/veratech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veratech-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://linkehr.veratech.es/getlinkehr.html
- group: company
  title: ''
  type: Website
  url: https://veratech.es/
- group: docs
  title: ''
  type: Documentation
  url: https://linkehr.veratech.es/modules.html
- group: docs
  title: ''
  type: Manual
  url: https://linkehr.veratech.es/data/LinkEHRStudioManual.pdf
- group: other
  title: ''
  type: Download
  url: https://linkehr.veratech.es/getlinkehr.html
- group: operate
  title: ''
  type: Support
  url: http://help.veratech.es
- group: company
  title: ''
  type: Blog
  url: https://veratech.es/noticias/
- group: operate
  title: ''
  type: Contact
  url: https://veratech.es/hablemos/
- group: company
  title: ''
  type: Careers
  url: https://veratech.es/trabaja-con-nosotros/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veratech.es/aviso-legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veratech.es/politica-privacidad/
- group: other
  title: ''
  type: CookiePolicy
  url: https://veratech.es/cookies/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/veratech-for-health/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/veratech
- group: operate
  href: https://artifacts.apis.io/veratech/changelog/veratech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veratech-changelog.yml
- group: design
  href: https://artifacts.apis.io/veratech/lifecycle/veratech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/veratech-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/veratech/packages/veratech-packages.yml
  title: ''
  type: Packages
  url: packages/veratech-packages.yml
- group: commercial
  href: https://artifacts.apis.io/veratech/plans/veratech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veratech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veratech/conformance/veratech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veratech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veratech/llms/veratech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veratech-llms.txt
- group: auth
  href: https://artifacts.apis.io/veratech/security/veratech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veratech-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/veratech/terms/veratech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/veratech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/veratech/privacy/veratech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veratech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/veratech/eligibility/veratech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/veratech-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/veratech/data-license/veratech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/veratech-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: VeraTech for Health sells consulting plus the LinkEHR desktop/server tooling and has no developer program at all — full contract discovery across every company-controlled host found no OpenAPI, GraphQL, MCP, WSDL or AsyncAPI, no /.well-known/ document, no SDK in any public registry and no GitHub organization; the only machine-readable file the company serves is a Yoast-generated /llms.txt, and its live openEHR-to-FHIR transformer at openehr2fhir.veratech.es is a browser-only app with no documented endpoint.
  evidence:
  - status: 404
    url: https://veratech.es/openapi.json
  - status: 404
    url: https://linkehr.veratech.es/openapi.json
  - status: 404
    url: https://openehr2fhir.veratech.es/openehr2fhir/v3/api-docs
  - status: 404
    url: https://veratech.es/.well-known/api-catalog
  - status: 404
    url: https://veratech.es/.well-known/agent-card.json
  - status: 404
    url: https://registry.npmjs.org/linkehr
  - status: 200
    url: https://veratech.es/llms.txt
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: VeraTech for Health S.L. is a Spanish semantic-interoperability consultancy and health-data tooling vendor, founded in 2010 in Valencia as a spin-off of the Biomedical Informatics group (IBIME) at the Universitat Politecnica de Valencia and based at BIOHUB VLC. It helps hospitals, regional health services and research networks make clinical data comprehensible and reusable, combining advisory work, an interoperability office model and applied innovation (NLP, knowledge graphs, machine learning) with its own LinkEHR Interoperability Platform. LinkEHR is a set of desktop and server tools for authoring clinical information models as archetypes and normalizing legacy clinical data into openEHR, ISO/EN 13606, HL7 CDA, HL7 FHIR, OMOP CDM and CDISC ODM. Veratech is an official openEHR training provider for CatSalut, is EHDEN-accredited for OMOP CDM mapping, and works on SNOMED CT adoption in the Spanish national health system. It publishes no public developer program, no API and no
  machine-readable contract; its software is distributed as downloadable builds and commercially licensed modules sold through direct contact.
image: https://www.veratech.es/wp-content/uploads/2025/03/VT_15Aniversario-negativo.png
layout: provider
modified: '2026-09-02'
name: Veratech for Health
nav: Providers
network: true
overview: 'Veratech for Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Data, Semantic Interoperability, and openEHR.


  Veratech for Health''s developer surface includes pricing, documentation, support, engineering blog, changelog, and 21 more developer resources.'
plans:
- name: Veratech for Health Plans Pricing
  plan_count: 2
  slug: veratech-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Veratech for Health Rate Limits
  slug: veratech-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 12.1
      score: 7.6
      weight: 0.15
    base: 20.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.53
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 10.5
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/veratech/veratech-2026-10-11T132835.png
security:
- kind: domain-security
  name: Veratech for Health Domain Security
  slug: veratech-domain-security
  summary_line: DMARC
slug: veratech
tags:
- Company
- Healthcare
- Health Data
- Semantic Interoperability
- openEHR
- FHIR
- ISO 13606
- SNOMED CT
- OMOP CDM
- Clinical Data
- Electronic Health Records
- Consulting
- Spain
website: https://veratech.es/
---
