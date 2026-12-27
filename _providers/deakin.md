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
api_count: 8
apis:
- description: Deakin's Shibboleth identity provider, self-hosted and self-described. The EntityDescriptor at https://signon.deakin.edu.au/idp/shibboleth declares protocol support for SAML 2.0, a signing and an encr
  name: Deakin University SAML 2.0 Identity Provider
  slug: saml-idp
- description: The federation-registered deployment of the same entityID. In the AAF production aggregate, https://signon.deakin.edu.au/idp/shibboleth carries SingleSignOnService locations on aaf.deakin.edu.au, whic
  name: Deakin University federated SSO (AAF Rapid IdP)
  slug: aaf-federated-idp
- description: 'Deakin''s research data portal, used to share datasets and collected materials with the Australian research community. Institution-operated: dataportal.deakin.edu.au CNAMEs to aafapp-p7-web-2020013100-'
  name: Deakin Data Portal
  slug: dataportal
- description: Deakin Research Online is Deakin's institutional research repository, running on figshare. dro.deakin.edu.au is a CNAME to proxy-eu-01.figshare.com and returns HTTP 202 with a zero-byte body to automa
  name: Deakin Research Online (DRO) — figshare tenant
  slug: dro-figshare
- description: Deakin's learning management system. d2l.deakin.edu.au CNAMEs to deakin.brightspace.com on AWS ap-southeast-2. Its keyless D2L Valence version manifest at /d2l/api/versions/ answers HTTP 200 with appl
  name: CloudDeakin — D2L Brightspace tenant
  slug: clouddeakin
- description: Library discovery for Deakin. library.deakin.edu.au resolves to 216.147.221.162, which whois attributes to Ex Libris (USA) Inc. (netname EXLIBRIS-20-1) — a vendor platform under a Deakin hostname. The
  name: Deakin University Library catalogue — Ex Libris tenant
  slug: library-discovery
- description: Deakin's own DataCite repository account, held under the ARDC (Australian Research Data Commons) consortium since 2020-05-14, with DOI prefix 10.26187. 4,597 DOIs are registered against it and 4,596 c
  name: Deakin University DataCite repository (ARDCX.DEAKIN)
  slug: datacite-repository
- description: Deakin is a Crossref member depositing its own DOIs under prefix 10.21153 — 1,303 works, predominantly journal articles from its scholarly publishing. Publicly queryable through the Crossref REST API.
  name: Deakin University Crossref membership (member 8935)
  slug: crossref-member
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.deakin.edu.au/
- group: other
  href: https://artifacts.apis.io/deakin/identity-federation/deakin-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/deakin-identity-federation.yml
- group: design
  href: https://artifacts.apis.io/deakin/conformance/deakin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deakin-conformance.yml
- group: other
  title: ''
  type: OpenData
  url: https://dataportal.deakin.edu.au/
- group: other
  title: ''
  type: ResearchRepository
  url: https://dro.deakin.edu.au/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.deakin.edu.au/library
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.deakin.edu.au/study/find-a-course
- group: other
  title: ''
  type: AIPolicy
  url: https://www.deakin.edu.au/about-deakin/why-deakin/generative-artificial-intelligence
- group: build
  title: ''
  type: AITooling
  url: https://www.deakin.edu.au/students/study-support/study-resources/artificial-intelligence
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Deakin
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/school/deakin-university/
- group: company
  title: ''
  type: Blog
  url: https://blogs.deakin.edu.au/
- group: auth
  href: https://artifacts.apis.io/deakin/security/deakin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deakin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/deakin/plans/deakin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deakin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deakin/rate-limits/deakin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deakin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deakin/finops/deakin-finops.yml
  title: ''
  type: FinOps
  url: finops/deakin-finops.yml
- group: other
  href: https://artifacts.apis.io/deakin/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Deakin University is a public research university in Victoria, Australia, with campuses in Geelong, Warrnambool and Melbourne. Its genuinely institution-operated programmable footprint is small, real, and entirely in identity federation. Deakin self-publishes a complete SAML 2.0 EntityDescriptor at signon.deakin.edu.au/idp/shibboleth for a Shibboleth identity provider it runs on its own APNIC address space (128.184.0.0/16, netname DEAKINUNIVERSITY) under a Deakin-procured DigiCert certificate, and it registers that IdP plus three production service providers — the Deakin Data Portal, Envirocare and OT Simulations — in the Australian Access Federation. That metadata document is the only institution-operated machine-readable contract in this profile, and it is what earns Deakin its SAML and Shibboleth conformance. Deakin is also the registrant behind 4,597 DataCite DOIs (prefix 10.26187, repository ARDCX.DEAKIN under ARDC) and 1,303 Crossref deposits (member 8935, prefix 10.21153).
  Everything else that looks like a Deakin API belongs to a platform Deakin buys: Deakin Research Online is figshare (dro.deakin.edu.au CNAMEs to proxy-eu-01.figshare.com), CloudDeakin is D2L Brightspace (d2l.deakin.edu.au CNAMEs to deakin.brightspace.com, and its keyless Valence version manifest is the only JSON API answering on any deakin.edu.au host), library discovery resolves into Ex Libris address space, and the federated SSO endpoints registered with AAF sit on AAF''s managed Rapid IdP on Amazon infrastructure. Those are recorded here as tenant relationships, not as Deakin contracts. There is no central developer portal, no institution-operated OAI-PMH endpoint, and no public course or campus API. The wider deakin.edu.au web estate — www, blogs, the Data Portal, the handbook — sits behind F5/Shape bot protection that answers automated clients with a JavaScript challenge, so it is not machine-readable at all.'
finops:
- has_sources: true
  method: generated
  name: Deakin University Finops
  primary_unit: ''
  service_category: Education
  slug: deakin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deakin.png
layout: provider
modified: '2026-08-30'
name: Deakin University
nav: Providers
network: true
overview: 'Deakin University is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Research, and Australia.


  Deakin University''s developer surface includes GitHub presence, engineering blog, and 15 more developer resources.'
plans:
- name: Deakin University Plans Pricing
  plan_count: 2
  slug: deakin-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Deakin University Rate Limits
  slug: deakin-rate-limits
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 18.4
      score: 8.0
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 12.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deakin/deakin-2026-06-20T175744.png
security:
- kind: domain-security
  name: Deakin University Domain Security
  slug: deakin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deakin
tags:
- Education
- Higher Education
- University
- Research
- Australia
- Victoria
- Identity Federation
- Research Repository
- Research Data
- LMS
website: https://www.deakin.edu.au/
---
