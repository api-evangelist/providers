---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 2
  name: University of Pennsylvania Agentic Access
  operation_count: 71
  slug: university-of-pennsylvania-agentic-access
  summary_line: 71 operations · 30 acting · 2 human-in-the-loop
api_count: 3
apis:
- baseURL: https://penncourseplan.com/api
  baseurl_source: declared
  description: 'One API, four student-facing products: Penn Course Alert (PCA), Penn Course Plan (PCP), Penn Course Review (PCR) and Penn Degree Plan (PDP), plus a shared Accounts resource. The live OpenAPI 3.0.2 doc'
  name: Penn Courses API (Penn Course Alert / Plan / Review / Degree Plan)
  slug: penn-courses
- description: JSON API behind Penn Clubs, the student-organization directory that Penn's Office of Student Affairs adopted as its official student-group registration system. /api/clubs returned HTTP 200 JSON anonym
  name: Penn Clubs API
  slug: penn-clubs
- description: Open-source Python client maintained by Penn Labs wrapping Penn data services. Published documentation at penn-sdk.readthedocs.io returned HTTP 200. An SDK is a client, not an institution-operated sur
  name: Penn SDK (Python)
  slug: penn-sdk-python
- description: 'Open-source JavaScript/Node client from Penn Labs. Documentation is hosted on js.org, a community subdomain service, at penn-sdk.js.org (HTTP 200) — a code/docs host, not a vendor platform, but not a '
  name: Penn SDK (JavaScript / Node)
  slug: penn-sdk-js
- description: Penn's Shibboleth identity provider publishes a signed SAML 2.0 EntityDescriptor at a well-known location (HTTP 200, application/xml, entityID https://idp.pennkey.upenn.edu/idp/shibboleth), carrying t
  name: PennKey Identity Provider — SAML 2.0 / Shibboleth Metadata
  slug: pennkey-identity-provider
- description: DSpace 7.6 HAL+JSON REST API on Penn's own host. The API root returned HTTP 200 advertising dspaceName "ScholarlyCommons at Penn" and the full DSpace link relation set; content endpoints require authe
  name: ScholarlyCommons at Penn — DSpace REST API
  slug: scholarlycommons-rest
- description: 'Penn Libraries'' digital repository at colenda.library.upenn.edu exposes a Blacklight/Solr JSON search response (/catalog.json returned HTTP 200, ~59 KB, anonymous). Institution-operated on Penn''s own '
  name: Colenda Digital Repository — Search JSON
  slug: colenda
- description: Penn Libraries' bulk open-data site publishing high-resolution manuscript images and TEI/XML descriptions in the public domain, laid out as a plainly-navigable directory tree (openn.library.upenn.edu/
  name: OPenn — Open Manuscript Data
  slug: openn
- baseURL: https://penncourseplan.com/api
  baseurl_source: declared
  conformant_ops: 2
  description: Bibliographic search and record retrieval.
  name: University of Pennsylvania Catalog API
  slug: university-of-pennsylvania-catalog-api
- baseURL: https://penncourseplan.com/api
  baseurl_source: declared
  description: The Request API from University of Pennsylvania — 1 operation(s) for request.
  name: University of Pennsylvania Request API
  slug: university-of-pennsylvania-request-api
artifact_total: 51
collections:
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [Accounts] User API
  slug: open-university-of-pennsylvania-accounts-user-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCA] Registration API
  slug: open-university-of-pennsylvania-pca-registration-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCA] Registration History API
  slug: open-university-of-pennsylvania-pca-registration-history-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCP] Break API
  slug: open-university-of-pennsylvania-pcp-break-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCP] Calendar API
  slug: open-university-of-pennsylvania-pcp-calendar-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCP] Course Recommendations API
  slug: open-university-of-pennsylvania-pcp-course-recommendations-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCP] Primary Schedule API
  slug: open-university-of-pennsylvania-pcp-primary-schedule-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCP] Schedule API
  slug: open-university-of-pennsylvania-pcp-schedule-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCR] Autocomplete Dump API
  slug: open-university-of-pennsylvania-pcr-autocomplete-dump-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCR] Plots API
  slug: open-university-of-pennsylvania-pcr-plots-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCx] Attributes API
  slug: open-university-of-pennsylvania-pcx-attributes-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCx] Course API
  slug: open-university-of-pennsylvania-pcx-course-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCx] Friendship API
  slug: open-university-of-pennsylvania-pcx-friendship-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCx] Healths API
  slug: open-university-of-pennsylvania-pcx-healths-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCx] NGSS Restrictions API
  slug: open-university-of-pennsylvania-pcx-ngss-restrictions-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCx] Pre-NGSS Requirements API
  slug: open-university-of-pennsylvania-pcx-pre-ngss-requirements-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCx] Section API
  slug: open-university-of-pennsylvania-pcx-section-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PCx] Status Updates API
  slug: open-university-of-pennsylvania-pcx-status-updates-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PDP] Degree API
  slug: open-university-of-pennsylvania-pdp-degree-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PDP] Degree Plan Detail API
  slug: open-university-of-pennsylvania-pdp-degree-plan-detail-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PDP] Degree Plan Lists API
  slug: open-university-of-pennsylvania-pdp-degree-plan-lists-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PDP] Docked Course API
  slug: open-university-of-pennsylvania-pdp-docked-course-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PDP] Fulfillment API
  slug: open-university-of-pennsylvania-pdp-fulfillment-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PDP] Onboard From Transcript API
  slug: open-university-of-pennsylvania-pdp-onboard-from-transcript-api
- collection_type: open
  name: Penn Courses API Documentation [Accounts] User [Accounts] User [PDP] Satisfied Rule Lists API
  slug: open-university-of-pennsylvania-pdp-satisfied-rule-lists-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.upenn.edu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upenn
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/pennlabs
- group: docs
  title: ''
  type: Documentation
  url: https://pennlabs.org/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upenn.edu/about/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://penntoday.upenn.edu/rss.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-pennsylvania/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.pennkey.upenn.edu/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://repository.upenn.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://find.library.upenn.edu/
- group: other
  title: ''
  type: OpenData
  url: https://openn.library.upenn.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.upenn.edu/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.med.upenn.edu/pmacs/
- group: other
  title: ''
  type: AIPolicy
  url: https://isc.upenn.edu/security/AI-guidance
- group: build
  title: ''
  type: AITooling
  url: https://cetli.upenn.edu/resources/generative-ai/penn-ai-guidance-and-policies/
- group: company
  title: ''
  type: About
  url: https://www.library.upenn.edu/about/policies/open-metadata
- group: agent
  href: https://artifacts.apis.io/university-of-pennsylvania/agentic-access/university-of-pennsylvania-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-pennsylvania-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-pennsylvania/security/university-of-pennsylvania-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-pennsylvania-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-pennsylvania/plans/university-of-pennsylvania-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-pennsylvania-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-pennsylvania/rate-limits/university-of-pennsylvania-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-pennsylvania-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-pennsylvania/finops/university-of-pennsylvania-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-pennsylvania-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-pennsylvania/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/university-of-pennsylvania/conformance/university-of-pennsylvania-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/university-of-pennsylvania-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-pennsylvania/authentication/university-of-pennsylvania-authentication.yml
  title: ''
  type: x-authentication
  url: authentication/university-of-pennsylvania-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-pennsylvania/errors/university-of-pennsylvania-errors.yml
  title: ''
  type: x-errors
  url: errors/university-of-pennsylvania-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-pennsylvania/lifecycle/university-of-pennsylvania-lifecycle.yml
  title: ''
  type: x-lifecycle
  url: lifecycle/university-of-pennsylvania-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-pennsylvania/terms/university-of-pennsylvania-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-pennsylvania-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-pennsylvania/data-license/university-of-pennsylvania-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-pennsylvania-data-license.yml
created: '2026-06-03'
description: 'The University of Pennsylvania (Penn) is a private Ivy League research university in Philadelphia. Penn operates no central developer portal and publishes no institution-wide API program, and the surface that the 2026-06-03 profile treated as its headline API — the Penn OpenData API on the ISC enterprise service bus — is retired: the host esb.isc-seo.upenn.edu no longer resolves and its documentation page returns a soft-404. What Penn genuinely operates is library and identity infrastructure: the PennKey Shibboleth identity provider, whose signed SAML 2.0 metadata resolves live in the InCommon federation; ScholarlyCommons at Penn, a DSpace 7.6 repository on Penn''s own domain serving a conformant OAI-PMH 2.0 endpoint over real Penn records; the Franklin catalog and the Colenda digital repository, both Blacklight applications with JSON twins on every page under Penn Libraries'' published open-metadata policy; and OPenn, a bulk open-data site of manuscript images and TEI descriptions.
  The far larger and better known surface — Penn Course Alert, Penn Course Plan, Penn Course Review, Penn Degree Plan and Penn Clubs, with a live 45-path OpenAPI at penncourseplan.com/api/openapi/ — is NOT operated by the university. It is built and run by Penn Labs, a non-profit student-run software organization, on domains registered to Penn Labs. Penn''s Office of Student Affairs adopted Penn Clubs as its official student-group registry, which is institutional endorsement of the product, not institutional operation of the API. Those surfaces are recorded here as tenant relationships so the relationship is preserved without crediting Penn for engineering it did not do.'
examples:
- key_count: 2
  name: University of Pennsylvania Course Detail Example
  slug: university-of-pennsylvania-course-detail-example
- key_count: 2
  name: University of Pennsylvania Section Detail Example
  slug: university-of-pennsylvania-section-detail-example
finops:
- has_sources: true
  method: generated
  name: University of Pennsylvania Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-pennsylvania-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-pennsylvania.png
json_schemas:
- name: CourseDetail
  property_count: 16
  slug: university-of-pennsylvania-course
- name: Schedule
  property_count: 7
  slug: university-of-pennsylvania-schedule
- name: SectionDetail
  property_count: 14
  slug: university-of-pennsylvania-section
json_structures:
- name: University of Pennsylvania Course Structure
  property_count: 11
  slug: university-of-pennsylvania-course-structure
- name: University of Pennsylvania Section Structure
  property_count: 8
  slug: university-of-pennsylvania-section-structure
jsonld:
- class_count: 18
  name: University Of Pennsylvania Context
  property_count: 5
  slug: university-of-pennsylvania-context
layout: provider
modified: '2026-08-19'
name: University of Pennsylvania
nav: Providers
network: true
overview: 'University of Pennsylvania publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Penn Courses API (Penn Course Alert / Plan / Review / Degree Plan), Catalog API, Request API, and 7 more. Tagged areas include Education, Higher Education, University, Research University, and Ivy League.


  The University of Pennsylvania catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Pennsylvania''s developer surface includes documentation, engineering blog, and 26 more developer resources.'
plans:
- name: University of Pennsylvania Plans Pricing
  plan_count: 2
  slug: university-of-pennsylvania-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: University of Pennsylvania Rate Limits
  slug: university-of-pennsylvania-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of Pennsylvania — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: university-of-pennsylvania-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: University of Pennsylvania API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 3
  slug: university-of-pennsylvania-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 32.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.82
  coverage:
    artifact_dirs: 27
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 54.6
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 6.5
      total: 31
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/university-of-pennsylvania/university-of-pennsylvania-2026-06-20T200220.png
security:
- kind: authentication
  name: University of Pennsylvania Authentication
  slug: university-of-pennsylvania-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Pennsylvania Domain Security
  slug: university-of-pennsylvania-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: university-of-pennsylvania
tags:
- Education
- Higher Education
- University
- Research University
- Ivy League
- United States
- Philadelphia
- Open Data
- Library
- Course Catalog
- Research Repository
- Identity Federation
- OAI-PMH
- Student Developers
website: https://www.upenn.edu/
---
