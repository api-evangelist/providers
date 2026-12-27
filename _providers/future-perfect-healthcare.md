---
access_model:
  confidence: high
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/557090777176539
- group: company
  title: ''
  type: Website
  url: https://www.healthcare.future-perfect.co/
- group: company
  title: ''
  type: Blog
  url: https://www.healthcare.future-perfect.co/index.php/latest-news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthcare.future-perfect.co/index.php/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/future-perfect-healthcare/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/FPerfect_health
- group: auth
  href: https://artifacts.apis.io/future-perfect-healthcare/security/future-perfect-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/future-perfect-healthcare-domain-security.yml
- group: design
  href: https://artifacts.apis.io/future-perfect-healthcare/conformance/future-perfect-healthcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/future-perfect-healthcare-conformance.yml
- group: auth
  href: https://artifacts.apis.io/future-perfect-healthcare/conformance/future-perfect-healthcare-conformance.yml
  title: ''
  type: Compliance
  url: conformance/future-perfect-healthcare-conformance.yml
- group: auth
  href: https://artifacts.apis.io/future-perfect-healthcare/authentication/future-perfect-healthcare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/future-perfect-healthcare-authentication.yml
- group: design
  href: https://artifacts.apis.io/future-perfect-healthcare/lifecycle/future-perfect-healthcare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/future-perfect-healthcare-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/future-perfect-healthcare/plans/future-perfect-healthcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/future-perfect-healthcare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/future-perfect-healthcare/rate-limits/future-perfect-healthcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/future-perfect-healthcare-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/future-perfect-healthcare/llms/future-perfect-healthcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/future-perfect-healthcare-llms.txt
- group: other
  href: https://artifacts.apis.io/future-perfect-healthcare/privacy/future-perfect-healthcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/future-perfect-healthcare-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: 'Future Perfect''s own G-Cloud 14 PANACEA entry answers "API: Yes", "API documentation: Yes" and "API documentation formats: Open API (also known as Swagger)", but that OpenAPI is supplied only to contracted customers — the company runs no developer portal at all, and every discovery path on its Joomla marketing site (/openapi.json, /swagger.json, /api-docs, /docs, /developers, /llms.txt and all seven /.well-known/ paths) returns the same 404 error page, with no api./docs./developer. subdomain resolving in DNS.'
  evidence:
  - status: 200
    url: https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/557090777176539
  - status: 404
    url: https://www.healthcare.future-perfect.co/openapi.json
  - status: 404
    url: https://www.healthcare.future-perfect.co/.well-known/api-catalog
  - status: 200
    url: https://www.healthcare.future-perfect.co/index.php/component/sppagebuilder/?view=page&id=531
  reason: customer-only-docs
  state: gated
created: '2026-09-02'
description: Future Perfect (Healthcare) Limited is a UK health-informatics company that builds PANACEA, an integrated care-pathway electronic record platform built on an openEHR clinical repository. PANACEA connects existing provider systems as nodes through single sign-on so that shared care records, Cancer Alliances, pathology networks and genomics registries can work from one real-time, vendor-neutral record rather than from siloed exports. Around it the company sells openEHR integration and development, clinical safety assurance to NHS DCB0129/DCB0160, hosting and co-development of AI clinical decision support, and UK resale of openEHR e-learning. It is a listed openEHR International industry partner (Bronze, renewed February 2026) and sells to the NHS through the UK G-Cloud 14 framework. The company declares that PANACEA exposes APIs for openEHR, HL7 v2 and FHIR data exchange, documented in OpenAPI, but publishes no developer portal, base URL or contract publicly.
image: https://www.healthcare.future-perfect.co/images/fav-fp300x.png
layout: provider
modified: '2026-09-02'
name: Future Perfect (Healthcare)
nav: Providers
network: true
overview: 'Future Perfect (Healthcare) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Electronic Health Records, and openEHR.


  Future Perfect (Healthcare)''s developer surface includes pricing, engineering blog, authentication, and 12 more developer resources.'
plans:
- name: Future Perfect (Healthcare) Plans Pricing
  plan_count: 3
  slug: future-perfect-healthcare-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Future Perfect (Healthcare) Rate Limits
  slug: future-perfect-healthcare-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    base: 19.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.02
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/future-perfect-healthcare/future-perfect-healthcare-2026-10-11T104735.png
security:
- kind: authentication
  name: Future Perfect (Healthcare) Authentication
  slug: future-perfect-healthcare-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Future Perfect (Healthcare) Domain Security
  slug: future-perfect-healthcare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: future-perfect-healthcare
tags:
- Company
- Healthcare
- Health IT
- Electronic Health Records
- openEHR
- Interoperability
- Clinical Decision Support
- Genomics
- Artificial Intelligence
- NHS
- United Kingdom
website: https://www.healthcare.future-perfect.co/
---
