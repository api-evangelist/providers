---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'Queen''s University Belfast operates a production Shibboleth SAML 2.0 Identity Provider registered in the UK Access Management Federation and, through it, eduGAIN. The signed SAML entity descriptor is '
  name: Queen's University Belfast Shibboleth Identity Provider (UK Access Management Federation)
  slug: identity-federation-idp
- description: Live OAI-PMH 2.0 metadata harvesting endpoint for the QUB Research Portal. Identify returns repositoryName "QUB Research Portal" with adminEmail puresupport@qub.ac.uk and an earliest datestamp of 2016
  name: Queen's University Belfast Research Portal — OAI-PMH harvesting endpoint
  slug: research-portal-oai
- description: The QUB tenancy of the Elsevier Pure Web Service API. The deployment is real and callable at https://pureadmin.qub.ac.uk/ws/api — an unauthenticated request returns HTTP 401 "Full authentication is re
  name: Queen's University Belfast Pure API deployment (Elsevier Pure tenancy)
  slug: pure-web-service-api
- description: The Queen's Canvas virtual learning environment, reachable at canvas.qub.ac.uk. The Canvas REST API responds on the QUB hostname (an unauthenticated GET /api/v1/courses returns 401 "user authorisation
  name: Queen's University Belfast Canvas LMS deployment (Instructure tenancy)
  slug: canvas-lms
- description: Queen's University Belfast is a DataCite consortium organization (provider jxtg) and has operated a registered DataCite repository client, BL.QUB, since 2015, through which the Research Portal mints D
  name: Queen's University Belfast Research Portal — DataCite repository client
  slug: datacite-repository-client
artifact_total: 9
common:
- group: company
  title: ''
  type: Blog
  url: https://www.qub.ac.uk/News/
- group: company
  title: ''
  type: Website
  url: https://www.qub.ac.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.qub.ac.uk/directorates/InformationServices/TheLibrary/ResearchSupport/OpenResearch/
- group: other
  title: ''
  type: ResearchRepository
  url: https://pure.qub.ac.uk/
- group: other
  title: ''
  type: IdentityFederation
  url: http://mdq.ukfederation.org.uk/entities/https%3A%2F%2Fqub.ac.uk%2Fshibboleth
- group: build
  title: ''
  type: LibraryCatalog
  url: https://qub.primo.exlibrisgroup.com/discovery/search?vid=44QSUB_INST:QUB
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.qub.ac.uk/courses/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.ni-hpc.ac.uk/
- group: other
  title: ''
  type: AIPolicy
  url: https://blogs.qub.ac.uk/digitallearning/ai/ai-in-research/qub-guidance-on-responsible-use-of-ai-in-research/
- group: build
  title: ''
  type: AITooling
  url: https://libguides.qub.ac.uk/AILibrary
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qub.ac.uk/about/website/privacy-and-cookies/
- group: other
  title: ''
  type: Accessibility
  url: https://www.qub.ac.uk/about/website/accessibility-statement/
- group: operate
  title: ''
  type: Support
  url: https://www.qub.ac.uk/contact/ask-a-question/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/queens-university-belfast/
- group: design
  href: https://artifacts.apis.io/queens-university-belfast/conformance/queens-university-belfast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/queens-university-belfast-conformance.yml
- group: auth
  href: https://artifacts.apis.io/queens-university-belfast/security/queens-university-belfast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/queens-university-belfast-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/queens-university-belfast/plans/queens-university-belfast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/queens-university-belfast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/queens-university-belfast/rate-limits/queens-university-belfast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/queens-university-belfast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/queens-university-belfast/finops/queens-university-belfast-finops.yml
  title: ''
  type: FinOps
  url: finops/queens-university-belfast-finops.yml
- group: other
  href: https://artifacts.apis.io/queens-university-belfast/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/queens-university-belfast/privacy/queens-university-belfast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/queens-university-belfast-privacy-policy.yml
created: '2026-06-03'
description: 'Queen''s University Belfast is a public research-intensive university in Belfast, Northern Ireland, founded in 1845 and a member of the Russell Group. Its programmable footprint is almost entirely a buyer''s footprint rather than a builder''s: there is no central developer portal, no api.qub.ac.uk, no institutional open-data portal, and no institution-authored OpenAPI. The research surface people mistake for QUB engineering is an Elsevier Pure tenancy — pure.qub.ac.uk and pureadmin.qub.ac.uk both CNAME into eu.prod.elsevierpure.com, and the OpenAPI served there is titled "Pure API" with contact pure-support@elsevier.com, so the data is QUB''s and the contract is Elsevier''s. The same pattern holds for the VLE (Canvas at canvas.qub.ac.uk, CNAME qub-vanity.instructure.com) and library discovery (Ex Libris Primo at qub.primo.exlibrisgroup.com). What QUB genuinely operates and publishes in machine-readable form is its identity federation: a production Shibboleth SAML 2.0 Identity
  Provider (entityID https://qub.ac.uk/shibboleth) registered in the UK Access Management Federation, which also hosts federated identity for the Healthcare Library of Northern Ireland and AFBI. Alongside that sit a live OAI-PMH 2.0 harvesting endpoint for the Research Portal, a registered DataCite repository client (BL.QUB, 2015), a school-level Crossref membership, and the NI-HPC / Kelvin2 national high-performance computing service, whose site runs on QUB''s own web platform. This profile deliberately records those tenancies as relationships rather than as QUB''s own contracts.'
finops:
- has_sources: true
  method: generated
  name: Queen's University Belfast Finops
  primary_unit: ''
  service_category: Education
  slug: queens-university-belfast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/queens-university-belfast.png
layout: provider
modified: '2026-10-06'
name: Queen's University Belfast
nav: Providers
network: true
overview: 'Queen''s University Belfast is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Research, and United Kingdom.


  Queen''s University Belfast''s developer surface includes engineering blog, documentation, support, and 18 more developer resources.'
plans:
- name: Queen's University Belfast Plans Pricing
  plan_count: 2
  slug: queens-university-belfast-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Queen's University Belfast Rate Limits
  slug: queens-university-belfast-rate-limits
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 18.4
      score: 10.6
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/queens-university-belfast/queens-university-belfast-2026-10-11T192056.png
security:
- kind: domain-security
  name: Queen's University Belfast Domain Security
  slug: queens-university-belfast-domain-security
  summary_line: TLSv1.3 · DMARC
slug: queens-university-belfast
tags:
- University
- Higher Education
- Education
- Research
- United Kingdom
- Northern Ireland
- Russell Group
- Identity Federation
- Research Repository
- Open Access
- OAI-PMH
- Shibboleth
- SAML
- Research Computing
website: https://www.qub.ac.uk/
---
