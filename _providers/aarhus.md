---
access_model:
  confidence: high
  label: Free · Open OAI-PMH harvesting, no signup; Pure REST is credentialed
  onboarding: unknown
  pricing: free
  public: true
  source:
  - conformance/aarhus-conformance.yml
  trial: false
  try_now: true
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
api_count: 5
apis:
- description: 'Open Archives Initiative Protocol for Metadata Harvesting 2.0 service for Aarhus University''s research record. Verified live on 2026-08-30: the Identify verb returns repositoryName "Aarhus University"'
  name: Aarhus University OAI-PMH Metadata Service
  slug: pure-oai
- description: Aarhus University's deployment of the Elsevier Pure research information system REST API. The data is Aarhus's — its researchers, projects, research outputs and organisational units — and the deployme
  name: Elsevier Pure REST API — Aarhus University deployment
  slug: pure-rest
- description: kursuskatalog.au.dk is Aarhus University's public course catalogue, built and operated by the university on its own domain and served through AU's own CDN and font hosts. It is a web application only.
  name: Aarhus University Course Catalogue
  provenance: unpublished
  slug: course-catalogue
- description: timetable.au.dk is Aarhus University's timetabling service. The host is the university's own, but the product is MyTimetable by Semestry — the served page identifies itself as "Powered by MyTimetable,
  name: Aarhus University Timetable (MyTimetable)
  slug: timetable
- description: erda.au.dk is Aarhus University's Electronic Research Data Archive, running on the university's own infrastructure with AU and external user sign-in paths and companion hosts at int.erda.au.dk, cert.e
  name: Aarhus University ERDA Research Data Archive
  provenance: unpublished
  slug: erda
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://www.au.dk/en/
- group: company
  title: ''
  type: About
  url: https://www.au.dk/en/about/profile/
- group: other
  title: ''
  type: ResearchRepository
  url: https://pure.au.dk/portal/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://kursuskatalog.au.dk/en
- group: other
  title: ''
  type: IdentityFederation
  url: https://wayf.au.dk/
- group: other
  title: ''
  type: ResearchComputing
  url: https://genome.au.dk/
- group: docs
  title: ''
  type: Documentation
  url: https://genome.au.dk/docs/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://library.au.dk/en
- group: other
  title: ''
  type: AIPolicy
  url: https://studerende.au.dk/en/gai
- group: build
  title: ''
  type: AITooling
  url: https://medarbejdere.au.dk/en/administration/it/guides/using-gai-responsibly
- group: other
  title: ''
  type: AIPolicy
  url: https://educate.au.dk/en/teaching-with-technology/chatbots
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://international.au.dk/about/profile/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://international.au.dk/about/profile/cookies-policy/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://au.dk/.well-known/security.txt
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cs-au-dk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/aarhus-university/
- group: design
  href: https://artifacts.apis.io/aarhus/conformance/aarhus-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/aarhus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aarhus/security/aarhus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aarhus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aarhus/security/aarhus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aarhus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aarhus/plans/aarhus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aarhus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aarhus/rate-limits/aarhus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aarhus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aarhus/finops/aarhus-finops.yml
  title: ''
  type: FinOps
  url: finops/aarhus-finops.yml
- group: other
  href: https://artifacts.apis.io/aarhus/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/aarhus/privacy/aarhus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aarhus-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/aarhus/ai-preferences/aarhus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aarhus-ai-preferences.yml
created: '2026-06-03'
description: 'Aarhus University (Aarhus Universitet) is a public research university in Aarhus, Denmark, founded in 1928, with roughly 38,000 students across five faculties. It operates no central developer portal, no public API program, and no general-purpose institutional API — api.au.dk, data.au.dk, developer.au.dk and opendata.au.dk do not resolve. Its one genuinely institution-operated, publicly readable machine-readable surface is the OAI-PMH metadata harvesting service at pure.au.dk/ws/oai, which is live and fully functional: it identifies itself as the Aarhus University repository, is administered from pure@au.dk, offers five metadata profiles including the Danish national research-database formats, and emits ORCID iDs for Aarhus researchers. Everything else in the university''s programmable footprint is a vendor''s product running under the institution''s name — the Elsevier Pure research information REST API at pure.au.dk/ws/api (gated, HTTP 401 without a key, and an Elsevier contract
  regardless of the host it is served from), the Semestry MyTimetable service at timetable.au.dk, and the ERDA/MiG research data archive at erda.au.dk. The kursuskatalog.au.dk course catalogue and the mitstudie.au.dk student self-service environment are web applications with no documented API. Aarhus is a member of WAYF, Denmark''s national identity federation, and operates a SAML identity provider scoped to au.dk behind it. Code activity lives in departmental GitHub organisations such as cs-au-dk rather than in any central engineering programme.'
finops:
- has_sources: true
  method: generated
  name: Aarhus University Finops
  primary_unit: ''
  service_category: Education
  slug: aarhus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aarhus.png
layout: provider
modified: '2026-08-30'
name: Aarhus University
nav: Providers
network: true
overview: 'Aarhus University is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Research, and Research Repository.


  Aarhus University''s developer surface includes documentation, GitHub presence, and 23 more developer resources.'
plans:
- name: Aarhus University Plans Pricing
  plan_count: 2
  slug: aarhus-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Aarhus University Rate Limits
  slug: aarhus-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 18.4
      score: 28.5
      weight: 0.15
    base: 20.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 22.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aarhus/aarhus-2026-06-20T163007.png
security:
- kind: domain-security
  name: Aarhus University Domain Security
  slug: aarhus-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Aarhus University Vulnerability Disclosure
  slug: aarhus-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aarhus
tags:
- University
- Higher Education
- Education
- Research
- Research Repository
- Open Access
- OAI-PMH
- Identity Federation
- Research Computing
- Course Catalog
- Denmark
- Nordic
- Europe
website: https://www.au.dk/en/
---
