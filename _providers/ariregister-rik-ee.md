---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Estonian e-Business Register (RIK) Agentic Access
  operation_count: 11
  slug: ariregister-rik-ee-agentic-access
  summary_line: 11 operations
api_count: 2
apis:
- description: SOAP/XML open data services of the e-Business Register (X-Road producer namespace arireg.x-road.eu), delivering real-time register data; WSDL published for production and test environments.
  name: Open Data API (XML Services)
  slug: xml-services
- baseURL: https://ar-rest.rik.ee
  baseurl_source: declared
  description: The beneficialOwners API from Estonian e-Business Register (RIK) — 1 operation(s) for beneficialowners.
  name: Estonian e-Business Register (RIK) Beneficial Owners API
  slug: ariregister-rik-ee-beneficialowners-api
- baseURL: https://ar-rest.rik.ee
  baseurl_source: declared
  description: The Company API from Estonian e-Business Register (RIK) — 7 operation(s) for company.
  name: Estonian e-Business Register (RIK) Company API
  slug: ariregister-rik-ee-company-api
- baseURL: https://ar-rest.rik.ee
  baseurl_source: declared
  description: The keyLogin API from Estonian e-Business Register (RIK) — 1 operation(s) for keylogin.
  name: Estonian e-Business Register (RIK) Key Login API
  slug: ariregister-rik-ee-keylogin-api
- baseURL: https://ar-rest.rik.ee
  baseurl_source: declared
  description: The Person API from Estonian e-Business Register (RIK) — 2 operation(s) for person.
  name: Estonian e-Business Register (RIK) Person API
  slug: ariregister-rik-ee-person-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/ariregister-rik-ee/agentic-access/ariregister-rik-ee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ariregister-rik-ee-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ariregister-rik-ee/rate-limits/ariregister-rik-ee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ariregister-rik-ee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ariregister-rik-ee/plans/ariregister-rik-ee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ariregister-rik-ee-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ariregister-rik-ee/rules/ariregister-rik-ee-rules.yml
  title: ''
  type: Spectral
  url: rules/ariregister-rik-ee-rules.yml
- group: design
  href: https://artifacts.apis.io/ariregister-rik-ee/json-ld/ariregister-rik-ee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ariregister-rik-ee-context.jsonld
- group: design
  href: https://artifacts.apis.io/ariregister-rik-ee/vocabulary/ariregister-rik-ee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ariregister-rik-ee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ariregister-rik-ee/data-model/ariregister-rik-ee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ariregister-rik-ee-data-model.yml
- group: design
  href: https://artifacts.apis.io/ariregister-rik-ee/conventions/ariregister-rik-ee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ariregister-rik-ee-conventions.yml
- group: start
  href: https://artifacts.apis.io/ariregister-rik-ee/sandbox/ariregister-rik-ee-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ariregister-rik-ee-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ariregister-rik-ee/errors/ariregister-rik-ee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ariregister-rik-ee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ariregister-rik-ee/conformance/ariregister-rik-ee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ariregister-rik-ee-conformance.yml
- group: other
  href: https://artifacts.apis.io/ariregister-rik-ee/hosts/ariregister-rik-ee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ariregister-rik-ee-hosts.yml
- group: other
  href: https://artifacts.apis.io/ariregister-rik-ee/vendors/ariregister-rik-ee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ariregister-rik-ee-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ariregister-rik-ee/authentication/ariregister-rik-ee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ariregister-rik-ee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ariregister-rik-ee/security/ariregister-rik-ee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariregister-rik-ee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ariregister.rik.ee/eng
- group: start
  title: ''
  type: DeveloperPortal
  url: https://avaandmed.ariregister.rik.ee/en
- group: docs
  title: ''
  type: Documentation
  url: https://avaandmed.ariregister.rik.ee/en/open-data-api/introduction-api-services
- group: docs
  title: ''
  type: APIReference
  url: https://ar-rest.rik.ee/docs
- group: operate
  title: ''
  type: Support
  url: https://abiinfo.rik.ee/index.php/en
- group: start
  title: ''
  type: Login
  url: https://ariregister.rik.ee/auth/aup?lang=eng
- group: commercial
  title: ''
  type: Pricing
  url: https://ariregister.rik.ee/eng/pricelist
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ariregister.rik.ee/eng/dataprotection
created: '2026-11-11'
description: The Estonian e-Business Register (e-Äriregister) is the official commercial register of Estonia, operated by the Centre of Registers and Information Systems (Registrite ja Infosüsteemide Keskus, RIK). It publishes company, related-person, beneficial-owner, annual-report and pledge data as open data through a REST API (ar-rest.rik.ee, API-key/bearer token), sixteen X-Road style SOAP/XML services (ariregxmlv6.rik.ee, WSDL published, test environment demo-ariregxmlv6.rik.ee) and daily open data downloads in JSON, XML and CSV. Use requires a free contract with RIK, except the autocomplete and e-invoice recipient services.
json_schemas:
- name: BeneficialOwnersResponse
  property_count: 5
  slug: ariregister-rik-ee-beneficial-owners-response
- name: CompanyCommercialPledgeDataResponse
  property_count: 5
  slug: ariregister-rik-ee-company-commercial-pledge-data-response
- name: CompanyDetailDataResponse
  property_count: 9
  slug: ariregister-rik-ee-company-detail-data-response
- name: CompanyGeneralDataResponse
  property_count: 5
  slug: ariregister-rik-ee-company-general-data-response
- name: CompanyRelatedPersonsResponse
  property_count: 5
  slug: ariregister-rik-ee-company-related-persons-response
- name: ReportResponse
  property_count: 2
  slug: ariregister-rik-ee-report-response
jsonld:
- class_count: 72
  name: Ariregister Rik Ee Context
  property_count: 262
  slug: ariregister-rik-ee-context
layout: provider
modified: '2026-11-11'
name: Estonian e-Business Register (RIK)
nav: Providers
network: true
overview: 'Estonian e-Business Register (RIK) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Beneficial Owners API, Company API, Key Login API, and 2 more. Tagged areas include Company, Government, Business Registry, Open Data, and Estonia.


  The Estonian e-Business Register (RIK) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Estonian e-Business Register (RIK)''s developer surface includes sandbox, authentication, documentation, API reference, support, pricing, and 17 more developer resources.'
plans:
- name: Estonian e-Business Register (RIK) Plans Pricing
  plan_count: 1
  slug: ariregister-rik-ee-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Estonian e-Business Register (RIK) Rate Limits
  slug: ariregister-rik-ee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Estonian e-Business Register (RIK) API Rules
  rule_count: 51
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 6
  slug: ariregister-rik-ee-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 13.3
      score: 17.2
      weight: 0.15
    base: 48.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.32
  coverage:
    artifact_dirs: 23
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 48.8
    discoverability: 62.5
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ariregister-rik-ee/ariregister-rik-ee-2026-12-08T192826.png
security:
- kind: authentication
  name: Estonian e-Business Register (RIK) Authentication
  slug: ariregister-rik-ee-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Estonian e-Business Register (RIK) Domain Security
  slug: ariregister-rik-ee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ariregister-rik-ee
tags:
- Company
- Government
- Business Registry
- Open Data
- Estonia
- Beneficial Ownership
- SOAP
- KYB
website: https://ariregister.rik.ee/eng
---
