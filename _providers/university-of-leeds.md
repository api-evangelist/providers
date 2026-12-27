---
access_model:
  confidence: high
  label: Free and open · no registration
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'RELATIONSHIP, NOT A CONTRACT. University of Leeds Libraries discovery and resource management run on the Ex Libris Alma library services platform with the Primo discovery layer. The tenancy is a real '
  name: Library Search (Ex Libris Alma / Primo) — tenancy
  slug: library-discovery-primo
- description: RELATIONSHIP, NOT A CONTRACT. Leeds' scholarly publications repository is White Rose Research Online, a shared EPrints platform operated by the White Rose University Consortium on behalf of Leeds, She
  name: White Rose Research Online (OAI-PMH) — consortium tenancy
  slug: white-rose-research-online
- baseURL: https://archive.researchdata.leeds.ac.uk/cgi/oai2
  baseurl_source: declared
  conformant_ops: 1
  description: Filtering vocabulary over the space dataset.
  name: University of Leeds Facets API
  slug: university-of-leeds-facets-api
- baseURL: https://archive.researchdata.leeds.ac.uk/cgi/oai2
  baseurl_source: declared
  description: IIIF Image API level 0 static tile service.
  name: University of Leeds IIIF Image API
  slug: university-of-leeds-iiif-image-api
- baseURL: https://archive.researchdata.leeds.ac.uk/cgi/oai2
  baseurl_source: declared
  description: Open Archives Initiative Protocol for Metadata Harvesting 2.0.
  name: University of Leeds OAI PMH API
  slug: university-of-leeds-oai-pmh-api
- baseURL: https://archive.researchdata.leeds.ac.uk/cgi/oai2
  baseurl_source: declared
  conformant_ops: 0
  description: Campus and library study spaces.
  name: University of Leeds Spaces API
  slug: university-of-leeds-spaces-api
- baseURL: https://eprints.whiterose.ac.uk/cgi/oai2
  baseurl_source: declared
  description: OpenSearch 1.1 description and search result feeds.
  name: University of Leeds Open Search API
  slug: university-of-leeds-open-search-api
artifact_total: 16
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/uol-library/spacefinder/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.leeds.ac.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uol-library
- group: build
  title: ''
  type: GitHub
  url: https://github.com/arc-leeds
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-leeds/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leeds.ac.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leeds.ac.uk/privacy
- group: operate
  title: ''
  type: Support
  url: https://it.leeds.ac.uk/it
- group: company
  title: ''
  type: Blog
  url: https://library.leeds.ac.uk/news
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalogue.leeds.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://archive.researchdata.leeds.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://leeds.primo.exlibrisgroup.com/discovery/search?vid=44LEE_INST:VU1
- group: other
  title: ''
  type: OpenData
  url: https://spacefinder.leeds.ac.uk/spaces.json
- group: other
  title: ''
  type: ResearchComputing
  url: https://arcdocs.leeds.ac.uk/
- group: other
  title: ''
  type: AIPolicy
  url: https://generative-ai.leeds.ac.uk/
- group: auth
  href: https://artifacts.apis.io/university-of-leeds/security/university-of-leeds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-leeds-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-leeds/plans/university-of-leeds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-leeds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-leeds/rate-limits/university-of-leeds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-leeds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-leeds/finops/university-of-leeds-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-leeds-finops.yml
- group: design
  href: https://artifacts.apis.io/university-of-leeds/conformance/university-of-leeds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-leeds-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-leeds/authentication/university-of-leeds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-leeds-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-leeds/scopes/university-of-leeds-scopes.yml
  title: ''
  type: Scopes
  url: scopes/university-of-leeds-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-leeds/errors/university-of-leeds-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-leeds-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-leeds/lifecycle/university-of-leeds-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-leeds-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-leeds/rules/university-of-leeds-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-leeds-rules.yml
- group: other
  href: https://artifacts.apis.io/university-of-leeds/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-leeds/terms/university-of-leeds-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-leeds-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-leeds/privacy/university-of-leeds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-leeds-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-leeds/data-license/university-of-leeds-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-leeds-data-license.yml
created: '2026-06-03'
description: 'The University of Leeds is a public research university in Leeds, United Kingdom, a member of the Russell Group, with more than 34,000 students and over 7,000 staff. Its programmable footprint is small, real, and almost entirely the work of one department: University of Leeds Libraries. Four surfaces were verified live on 2026-08-30 and every one of them runs on a leeds.ac.uk host under the institution''s own operation — two self-hosted EPrints repositories exposing OAI-PMH 2.0 (Research Data Leeds, and the Digital Library of digitised Special Collections), a IIIF Image API level 0 service behind the library floor plans, and Spacefinder, an unauthenticated JSON dataset of 68 campus study spaces with geolocation, opening hours, facilities and accessibility. All four are anonymous, keyless and read-only. There is no central developer portal, no API gateway, no registration, no status page, no changelog and no published OpenAPI — the four OpenAPI documents in this repository were
  derived by API Evangelist from probed responses, not published by Leeds. Library discovery is an Ex Libris Alma/Primo tenancy and the university''s publications repository is White Rose Research Online, a three-university consortium platform; both are recorded here as tenant relationships, not as Leeds contracts. Advanced Research Computing (ARC) operates the Aire HPC service for researchers, but its allocation and service surfaces are behind institutional login.'
examples:
- key_count: 9
  name: University of Leeds Floorplans Iiif Info Example
  slug: university-of-leeds-floorplans-iiif-info-example
finops:
- has_sources: true
  method: generated
  name: University of Leeds Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-leeds-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-leeds.png
json_schemas:
- name: University of Leeds Spacefinder Space
  property_count: 28
  slug: university-of-leeds-spacefinder-space
jsonld:
- class_count: 23
  name: University Of Leeds Context
  property_count: 2
  slug: university-of-leeds-context
layout: provider
modified: '2026-08-30'
name: University of Leeds
nav: Providers
network: true
overview: 'University of Leeds publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Facets API, IIIF Image API, OAI PMH API, and 4 more. Tagged areas include University, Higher Education, Education, United Kingdom, and Russell Group.


  The University of Leeds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Leeds'' developer surface includes GitHub presence, support, engineering blog, authentication, and 25 more developer resources.'
plans:
- name: University of Leeds Plans Pricing
  plan_count: 2
  slug: university-of-leeds-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: University of Leeds Rate Limits
  slug: university-of-leeds-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: University of Leeds API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: university-of-leeds-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 27.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.75
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 3.8
    contract_quality: 24.3
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 27.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-leeds/university-of-leeds-2026-10-11T131445.png
security:
- kind: authentication
  name: University of Leeds Authentication
  slug: university-of-leeds-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Leeds Domain Security
  slug: university-of-leeds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-leeds
tags:
- University
- Higher Education
- Education
- United Kingdom
- Russell Group
- Research Data
- Research Repository
- Library
- Open Data
- OAI-PMH
- IIIF
- Research Computing
- Digital Collections
website: https://www.leeds.ac.uk/
---
