---
access_model:
  confidence: high
  label: Free · No signup for the public library endpoints
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probes
  trial: false
  try_now: true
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
api_count: 7
apis:
- description: The REST API of Loughborough University Library's Koha integrated library system, served from the university's own koha.lboro.ac.uk host. The live description at /api/v1/ is a Swagger 2.0 document dec
  name: Loughborough University Library Catalogue API (Koha)
  slug: library-catalogue-api
- description: Loughborough's virtual learning environment, "Learn", is a Moodle instance self-hosted at learn.lboro.ac.uk in the university's own 158.125.161.0/24 address space. It runs as a 1EdTech (IMS Global) LT
  name: Loughborough Learn — LTI 1.3 Advantage Platform (Moodle)
  slug: learn-lti-platform
- description: 'Loughborough operates its own SAML 2.0 Identity Provider — SimpleSAMLphp, Loughborough-branded, at idp.lboro.ac.uk — and is registered in the UK Access Management Federation, which feeds eduGAIN. The '
  name: Loughborough University SAML 2.0 Identity Provider
  slug: identity-federation
- description: VuFind discovery layer at vufind.lboro.ac.uk, the public search interface over the Koha catalogue, on managed hosting by PTFS Europe (CNAME lboro-vufind.infrastructure.servers.ptfse.net). VuFind's Sea
  name: Loughborough University Library Discovery (VuFind)
  slug: vufind-discovery
- description: 'The Loughborough Research Repository is the university''s institutional repository for all research outputs, and it is a figshare tenancy: repository.lboro.ac.uk, lboro.figshare.com and the legacy dspa'
  name: Loughborough University Research Repository (figshare tenancy)
  slug: research-repository
- description: 'Loughborough''s reading lists run on Talis Aspire at lboro.rl.talis.com. The tenancy exposes linked data: https://lboro.rl.talis.com/index.json returns 200 application/json describing the institution i'
  name: Loughborough University Reading Lists (Talis Aspire tenancy)
  slug: reading-lists
- description: Room booking, opening hours and library event data run on Springshare LibCal at libcal.lboro.ac.uk (CNAME region-eu.libcal.com). The legacy keyless widget endpoint /api_hours_grid.php?iid=0&format=jso
  name: Loughborough University Library Hours and Bookings (Springshare LibCal tenancy)
  slug: libcal
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://www.lboro.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://koha.lboro.ac.uk/api/v1/
- group: other
  title: ''
  type: ResearchRepository
  url: https://repository.lboro.ac.uk/
- group: other
  title: ''
  type: IdentityFederation
  url: http://metadata.ukfederation.org.uk/ukfederation-metadata.xml
- group: design
  href: https://artifacts.apis.io/loughborough/conformance/loughborough-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loughborough-conformance.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LoughboroughUniversity
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/school/loughborough-university/
- group: company
  title: ''
  type: Blog
  url: https://www.lboro.ac.uk/news-events/rss/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lboro.ac.uk/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lboro.ac.uk/disclaimer/
- group: operate
  title: ''
  type: Support
  url: https://www.lboro.ac.uk/services/it/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lboro.ac.uk/services/library/research-support/
- group: other
  title: ''
  type: ProductPage
  url: https://www.lboro.ac.uk/services/it/topics/student-account/
- group: auth
  href: https://artifacts.apis.io/loughborough/security/loughborough-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loughborough-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/loughborough/plans/loughborough-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loughborough-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/loughborough/rate-limits/loughborough-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loughborough-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loughborough/finops/loughborough-finops.yml
  title: ''
  type: FinOps
  url: finops/loughborough-finops.yml
- group: other
  href: https://artifacts.apis.io/loughborough/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/loughborough/terms/loughborough-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loughborough-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loughborough/privacy/loughborough-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loughborough-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/loughborough/eligibility/loughborough-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loughborough-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/loughborough/data-license/loughborough-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loughborough-data-license.yml
created: '2026-06-03'
description: 'Loughborough University is a public research university in Leicestershire, United Kingdom, a member of the Midlands Innovation group, established 1909 and best known for sport science, engineering and design. It publishes no central developer portal, no open-data portal and no first-party OpenAPI, and no such thing was generated for it here. Two surfaces are unambiguously the university''s own and are recorded as such: a self-hosted Moodle ("Learn") on Loughborough''s own address space running as a 1EdTech LTI 1.3 Advantage platform with a publicly readable JWKS, and a SimpleSAMLphp SAML 2.0 Identity Provider registered in the UK Access Management Federation. Five more carry Loughborough''s data on someone else''s platform and are recorded as tenancies: a Koha library system whose REST API serves a live Swagger 2.0 description and nineteen keyless /public endpoints — the single most usable programmable surface the institution has, and hosted by PTFS Europe; a VuFind discovery
  layer whose Search API is deployed but closed; the Loughborough Research Repository, a figshare tenancy; Talis Aspire reading lists; and Springshare LibCal. Loughborough is also a DataCite member in its own right. No contract is stored under this slug, because none of the contracts are Loughborough''s to claim.'
examples:
- key_count: 7
  name: Loughborough University Koha Public Libraries Example
  slug: loughborough-koha-public-libraries-example
- key_count: 7
  name: Loughborough University Moodle Lti Jwks Example
  slug: loughborough-moodle-lti-jwks-example
finops:
- has_sources: true
  method: generated
  name: Loughborough University Finops
  primary_unit: ''
  service_category: Education
  slug: loughborough-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loughborough.png
layout: provider
modified: '2026-08-30'
name: Loughborough University
nav: Providers
network: true
overview: 'Loughborough University is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, United Kingdom, and Library.


  Loughborough University''s developer surface includes engineering blog, support, documentation, and 19 more developer resources.'
plans:
- name: Loughborough University Plans Pricing
  plan_count: 2
  slug: loughborough-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Loughborough University Rate Limits
  slug: loughborough-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.34
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 20.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loughborough/loughborough-2026-06-20T184729.png
security:
- kind: domain-security
  name: Loughborough University Domain Security
  slug: loughborough-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: loughborough
tags:
- Education
- Higher Education
- University
- United Kingdom
- Library
- Library Catalog
- Identity Federation
- LMS
- Research Data
- Open Access
- Repository
website: https://www.lboro.ac.uk/
---
