---
access_model:
  confidence: high
  label: Free · anonymous harvesting, no registration offered
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: POSTECH's own SAML 2.0 identity provider, entityID https://idpass.postech.ac.kr/idp/simplesamlphp, registered in KAFE (the Korea Access Federation, run on KREONET) since registrationInstant 2017-06-23
  name: POSTECH SAML 2.0 Identity Provider
  slug: identity-federation
- description: POSTECH's learning management system is an institution-hosted Moodle (coursemos distribution) acting as an LTI 1.3 Advantage platform, and unusually for this cohort its platform endpoints are publicly
  name: POSTECH LMS (PLMS) LTI 1.3 Advantage Platform
  slug: plms-lti
- description: The Moodle Web Services REST interface is enabled on POSTECH's LMS and is publicly reachable, but every anonymous call returns the moodle_exception errorcode invalidtoken. Tokens are issued inside the
  name: POSTECH LMS (PLMS) Moodle Web Services
  slug: plms-webservices
- description: POSTECH's tenancy on dCollection, the Korea Education and Research Information Service national digital thesis and dissertation distribution system. The relationship is evidenced from POSTECH's own OA
  name: POSTECH dCollection Thesis Repository (KERIS tenancy)
  slug: dcollection
- baseURL: https://oasis.postech.ac.kr/oai/request
  baseurl_source: declared
  description: Open Archives Initiative Protocol for Metadata Harvesting, version 2.0.
  name: Pohang University of Science and Technology OAI PMH API
  slug: postech-oai-pmh-api
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.postech.ac.kr/eng/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.postech.ac.kr/eng/usage-guide/privacy_policy.do
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.postech.ac.kr/kor/usage-guide/copyright_policy.do
- group: company
  title: ''
  type: LinkedIn
  url: https://kr.linkedin.com/school/pohang-university-of-science-and-technology/
- group: company
  title: ''
  type: Blog
  url: https://www.postech.ac.kr/eng/news-center/university_news.do
- group: other
  title: ''
  type: ResearchRepository
  url: https://oasis.postech.ac.kr/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://library.postech.ac.kr/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://plms.postech.ac.kr/local/ubion/course/lists.php?lang=en
- group: other
  title: ''
  type: IdentityFederation
  url: https://technical.edugain.org/api.php?action=show_entity&entityid=https://idpass.postech.ac.kr/idp/simplesamlphp&format=json
- group: start
  title: ''
  type: Portal
  url: https://podium.postech.ac.kr/
- group: auth
  href: https://artifacts.apis.io/postech/authentication/postech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postech-authentication.yml
- group: design
  href: https://artifacts.apis.io/postech/conformance/postech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postech-conformance.yml
- group: design
  href: https://artifacts.apis.io/postech/errors/postech-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/postech-errors.yml
- group: design
  href: https://artifacts.apis.io/postech/lifecycle/postech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/postech-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/postech/examples/postech-oasis-oai-pmh-examples.yml
  title: ''
  type: Examples
  url: examples/postech-oasis-oai-pmh-examples.yml
- group: auth
  href: https://artifacts.apis.io/postech/security/postech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postech-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/postech/plans/postech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postech/rate-limits/postech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postech/finops/postech-finops.yml
  title: ''
  type: FinOps
  url: finops/postech-finops.yml
- group: other
  href: https://artifacts.apis.io/postech/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/postech/terms/postech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/postech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/postech/privacy/postech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/postech-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/postech/data-license/postech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/postech-data-license.yml
created: '2026-06-03'
description: 'Pohang University of Science and Technology (POSTECH) is a private research university in Pohang, North Gyeongsang, South Korea, founded in 1986 by the steelmaker POSCO and consistently ranked inside the QS world top 100. POSTECH operates no developer portal, no open-data program and no API it authored itself — but it is not empty, and three genuinely institution-operated machine-readable surfaces were verified live on 2026-08-30, all of them on POSTECH''s own network (141.223.0.0/16). The OASIS institutional repository serves a fully anonymous OAI-PMH 2.0 harvesting endpoint over a corpus of 106,805 records in twelve metadata formats across 163 sets, reaching back to 2014. POSTECH runs its own SAML 2.0 identity provider at idpass.postech.ac.kr, registered in the KAFE federation since 2017 and resolvable through eduGAIN, supporting the REFEDS Research and Scholarship entity category and asserting SIRTFI — machine-readable institutional infrastructure that almost nothing in
  this cohort catalogues. And POSTECH''s LMS publishes a live, public LTI 1.3 Advantage platform keyset and OAuth 2.0 token endpoint, which most institution-hosted Moodles keep unreachable. Everything else is a login wall or someone else''s platform: the PODIUM portal, admissions and certificate systems are gated; the DSpace REST interface sits behind a JavaScript bot challenge that returns 200 with a challenge shell; and the thesis pipeline runs through postech.dcollection.net, a tenancy on the KERIS-operated national dCollection platform, recorded here as a relationship rather than as POSTECH''s engineering.'
finops:
- has_sources: true
  method: generated
  name: Pohang University of Science and Technology Finops
  primary_unit: ''
  service_category: Education
  slug: postech-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postech.png
jsonld:
- class_count: 15
  name: Postech Context
  property_count: 3
  slug: postech-context
layout: provider
modified: '2026-08-30'
name: Pohang University of Science and Technology
nav: Providers
network: true
overview: 'Pohang University of Science and Technology publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including OAI PMH API, and 4 more. Tagged areas include University, Higher Education, Education, South Korea, and Asia.


  The Pohang University of Science and Technology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pohang University of Science and Technology''s developer surface includes engineering blog, developer portal, authentication, code examples, and 19 more developer resources.'
plans:
- name: Pohang University of Science and Technology Plans Pricing
  plan_count: 2
  slug: postech-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Pohang University of Science and Technology Rate Limits
  slug: postech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Pohang University of Science and Technology API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: postech-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.28
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 25.2
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 28.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/postech/postech-2026-06-20T192013.png
security:
- kind: authentication
  name: Pohang University of Science and Technology Authentication
  slug: postech-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Pohang University of Science and Technology Domain Security
  slug: postech-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: postech
tags:
- University
- Higher Education
- Education
- South Korea
- Asia
- Private Research University
- Research
- Research Data
- Institutional Repository
- OAI-PMH
- DSpace
- Library
- Identity Federation
- SAML
- eduGAIN
- LTI
- LMS
- Course Catalog
website: https://www.postech.ac.kr/eng/
---
