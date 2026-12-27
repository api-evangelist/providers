---
access_model:
  confidence: medium
  label: Free · affiliation or request gated
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - probed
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: DTU operates its own security token service at sts.ait.dtu.dk (Microsoft AD FS) and publishes signed SAML 2.0 metadata and an OpenID Connect discovery document, both openly and without authentication.
  name: DTU Identity Federation (SAML 2.0 / WS-Federation / OpenID Connect)
  slug: identity-federation
- description: 'An OGC Web Processing Service 1.0.0 serving Global Wind Atlas results. The GetCapabilities document names DTU Wind Energy as the ows:ServiceProvider, with a Risø Campus, Roskilde address and a dtu.dk '
  name: Global Wind Atlas Web Processing Service
  slug: global-wind-atlas-wps
- description: 'DTU Library''s discovery interface, running on DTU''s own host on the open-source Blacklight stack rather than on a vendor SaaS domain. It publishes an OpenSearch 1.1 description document that resolves '
  name: DTU Findit — library discovery
  slug: findit
- description: DTU Data is DTU's institutional research data repository — DTU's records, DTU's DOIs, Figshare's platform and Figshare's contract. DTU records are scoped by Figshare institution id 379. The API that s
  name: DTU Data research data repository (Figshare tenant)
  slug: dtu-data
- description: DTU Orbit is DTU's research information database — publications, projects, activities, researcher and department profiles — deployed on Elsevier Pure. The public portal is on DTU's own host but is ser
  name: DTU Orbit research database (Elsevier Pure tenant)
  slug: orbit
- description: 'DTU''s learning management system, a D2L Brightspace deployment on a dtu.dk subdomain. Brightspace holds IMS Global LTI certification as a product, but that certification is D2L''s and DTU publishes no '
  name: DTU Learn (D2L Brightspace tenant)
  slug: learn
- description: 'DTU''s own course catalogue and timetable system, on DTU''s own host. It is not open: every path returns a small shell that forces a sign-in redirect, so no course data is machine-readable without insti'
  name: DTU course base (kurser.dtu.dk)
  slug: course-catalog
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.dtu.dk/english
- group: other
  title: ''
  type: IdentityFederation
  url: https://sts.ait.dtu.dk/FederationMetadata/2007-06/FederationMetadata.xml
- group: other
  title: ''
  type: ResearchRepository
  url: https://data.dtu.dk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://findit.dtu.dk/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://kurser.dtu.dk/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.hpc.dtu.dk/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.ai.dtu.dk/rules/
- group: build
  title: ''
  type: AITooling
  url: https://www.ai.dtu.dk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dtudk
- group: build
  title: ''
  type: GitHub
  url: https://github.com/DTUWindEnergy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/technical-university-of-denmark/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dtu.dk/english/about/strategy-policy/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dtu/authentication/dtu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dtu-authentication.yml
- group: design
  href: https://artifacts.apis.io/dtu/conformance/dtu-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/dtu-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dtu/security/dtu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dtu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dtu/plans/dtu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dtu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dtu/rate-limits/dtu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dtu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dtu/finops/dtu-finops.yml
  title: ''
  type: FinOps
  url: finops/dtu-finops.yml
- group: other
  href: https://artifacts.apis.io/dtu/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  title: ''
  type: Blog
  url: https://www.dtu.dk/english/news/all-news
- group: other
  href: https://artifacts.apis.io/dtu/privacy/dtu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dtu-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/dtu/ai-preferences/dtu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dtu-ai-preferences.yml
created: '2026-06-03'
description: 'The Technical University of Denmark (DTU) is a technical university in Kongens Lyngby, Denmark. DTU operates no central developer portal and publishes no OpenAPI-described public REST API of its own. Its two clearly institution-operated machine-readable surfaces are its identity federation — a DTU-run SAML 2.0 / WS-Federation / OpenID Connect token service at sts.ait.dtu.dk, registered in the Danish national federation WAYF and in eduGAIN — and the Global Wind Atlas OGC Web Processing Service, whose GetCapabilities document names DTU Wind Energy as the service provider with a dtu.dk contact. Everything that previously read as a DTU API was not: DTU Data (data.dtu.dk) is a Figshare tenant and DTU Orbit (orbit.dtu.dk) is an Elsevier Pure deployment, and both are recorded here as tenant relationships rather than DTU contracts. DTU Learn is a D2L Brightspace tenant. The course catalogue at kurser.dtu.dk is DTU-operated but sign-in gated. DTU maintains public GitHub organizations
  (dtudk, DTUWindEnergy) hosting affiliated open-source software.'
finops:
- has_sources: true
  method: generated
  name: Technical University of Denmark Finops
  primary_unit: ''
  service_category: Education
  slug: dtu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dtu.png
layout: provider
modified: '2026-08-30'
name: Technical University of Denmark
nav: Providers
network: true
overview: 'Technical University of Denmark is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Technical University, and Denmark.


  Technical University of Denmark''s developer surface includes GitHub presence, authentication, engineering blog, and 19 more developer resources.'
plans:
- name: Technical University of Denmark Plans Pricing
  plan_count: 2
  slug: dtu-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Technical University of Denmark Rate Limits
  slug: dtu-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 18.4
      score: 11.5
      weight: 0.15
    base: 19.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.09
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 18.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dtu/dtu-2026-06-20T180302.png
security:
- kind: authentication
  name: Technical University of Denmark Authentication
  slug: dtu-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Technical University of Denmark Domain Security
  slug: dtu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dtu
tags:
- Education
- Higher Education
- University
- Technical University
- Denmark
- Europe
- Identity Federation
- Research Data
- Library
- Course Catalog
- Wind Energy
website: https://www.dtu.dk/english
---
