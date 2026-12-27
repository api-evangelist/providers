---
access_model:
  confidence: high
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
  - scopes
  - security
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: UT Austin's Shibboleth identity provider, and the most under-catalogued class of institutional API surface. It publishes SAML 2.0 metadata at /idp/shibboleth (entityID https://enterprise.login.utexas.
  name: UT Austin Enterprise Identity Provider (SAML 2.0 + OpenID Connect)
  slug: enterprise-idp
- description: Public DSpace REST API for Texas ScholarWorks, the UT Libraries institutional repository of theses, dissertations, faculty research and open-access scholarship. The root document reports dspaceName "D
  name: Texas ScholarWorks DSpace REST API
  slug: scholarworks-rest
- description: OAI-PMH 2.0 metadata-harvesting endpoint for Texas ScholarWorks. An Identify request returns repositoryName "DSpace at UT Austin", baseURL https://repositories.lib.utexas.edu/server/oai/request, granu
  name: Texas ScholarWorks OAI-PMH Endpoint
  slug: scholarworks-oai
- description: 'UT Austin publishes and archives research datasets in the Texas Data Repository, a Dataverse instance operated by the Texas Digital Library and shared across Texas institutions. The instance reported '
  name: Texas Data Repository (Dataverse) — UT Austin collection
  slug: texas-data-repository
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: Manage Tapis application resources. Create, retrieve, update, etc.
  name: University of Texas at Austin Applications API
  slug: university-of-texas-at-austin-applications-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: The Archive transfers (Beta) API from University of Texas at Austin — 2 operation(s) for archive transfers (beta).
  name: University of Texas at Austin Archive transfers (Beta) API
  slug: university-of-texas-at-austin-archive-transfers-beta-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: A system that has *allowChildren* set to *true* allows for the creation of child systems based on it. This ability provides a way to easily clone and manage systems based on existing systems. Child sy
  name: University of Texas at Austin Child Systems API
  slug: university-of-texas-at-austin-child-systems-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: Download a file or directory. Not supported for all system types.
  name: University of Texas at Austin Content API
  slug: university-of-texas-at-austin-content-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: Manage Tapis system user access credentials.
  name: University of Texas at Austin Credentials API
  slug: university-of-texas-at-austin-credentials-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: Event publication
  name: University of Texas at Austin Events API
  slug: university-of-texas-at-austin-events-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: Manage file resources on Tapis systems. List, upload, copy, native operations, etc. Note that not all operations are supported for all system types.
  name: University of Texas at Austin File Operations API
  slug: university-of-texas-at-austin-file-operations-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: General service health and readiness
  name: University of Texas at Austin General API
  slug: university-of-texas-at-austin-general-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: manage job execution and data
  name: University of Texas at Austin Jobs API
  slug: university-of-texas-at-austin-jobs-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: The permissions model allows for fine grained access control of resources. The application owner may grant READ and MODIFY permission to specific users. MODIFY implies READ. Please note that Tapis als
  name: University of Texas at Austin Permissions API
  slug: university-of-texas-at-austin-permissions-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: The PostIts API from University of Texas at Austin — 4 operation(s) for postits.
  name: University of Texas at Austin Post Its API
  slug: university-of-texas-at-austin-postits-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: The Systems service supports managing Tapis scheduler profiles. An HPC center often has certain conventions and restrictions around the use of batch schedulers. A scheduler profile resource can be def
  name: University of Texas at Austin Scheduler Profiles API
  slug: university-of-texas-at-austin-scheduler-profiles-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: In addition to fine grained permissions support, Tapis also supports a higher level approach to granting access. This approach is known simply as *sharing*. The sharing API allows an application owner
  name: University of Texas at Austin Sharing API
  slug: university-of-texas-at-austin-sharing-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: manage job subscriptions
  name: University of Texas at Austin Subscriptions API
  slug: university-of-texas-at-austin-subscriptions-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: Manage Tapis system resources. Create, retrieve, update, etc.
  name: University of Texas at Austin Systems API
  slug: university-of-texas-at-austin-systems-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: Support for managing a sequence of test notifications.
  name: University of Texas at Austin Test API
  slug: university-of-texas-at-austin-test-api
- baseURL: https://tacc.tapis.io/v3
  baseurl_source: declared
  description: 'Manage file transfers between two systems. Initiate, cancel and retrieve status. Note that not all combinations of system types are supported. For example, transfers involving a GLOBUS system must be '
  name: University of Texas at Austin Transfers API
  slug: university-of-texas-at-austin-transfers-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/university-of-texas-at-austin/capabilities/university-of-texas-at-austin-capability-edges.yml
  title: University of Texas at Austin Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-texas-at-austin-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.utexas.edu/
- group: other
  title: ''
  type: ResearchComputing
  url: https://tacc.utexas.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://identity.utexas.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://repositories.lib.utexas.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://search.lib.utexas.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.utexas.edu/
- group: other
  title: ''
  type: OpenData
  url: https://dataverse.tdl.org/dataverse/utexas
- group: other
  title: ''
  type: AIPolicy
  url: https://ai.utexas.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tacc.utexas.edu/
- group: docs
  title: ''
  type: APIReference
  url: https://tapis.readthedocs.io/en/latest/technical/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TACC
- group: other
  title: ''
  type: OpenSourceProgramOffice
  url: https://opensource.utexas.edu/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.utexas.edu/site-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://security.utexas.edu/policies
- group: operate
  title: ''
  type: Support
  url: https://tacc.utexas.edu/about/help/
- group: company
  title: ''
  type: Blog
  url: https://news.utexas.edu/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-texas-at-austin/
- group: auth
  href: https://artifacts.apis.io/university-of-texas-at-austin/security/university-of-texas-at-austin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-texas-at-austin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-texas-at-austin/plans/university-of-texas-at-austin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-texas-at-austin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-texas-at-austin/rate-limits/university-of-texas-at-austin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-texas-at-austin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-texas-at-austin/finops/university-of-texas-at-austin-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-texas-at-austin-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-texas-at-austin/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'The University of Texas at Austin is a flagship public research university in Austin, Texas, United States, and the largest institution in the University of Texas System. It operates no central developer portal, publishes no institution-wide API catalog, and its enterprise integration APIs (Identity and Access Management, student and financial systems) are gated behind UT EID authentication and an internal ServiceNow request process, so they are not publicly readable. What UT Austin does genuinely operate and expose publicly is narrower and more specific than a portal: the Tapis v3 research-computing platform, designed, built and run by the Texas Advanced Computing Center — an organized research unit of UT Austin — which serves five OpenAPI-described services (Systems, Files, Apps, Jobs, Notifications) on its production TACC tenant; an InCommon-registered Shibboleth identity provider publishing both SAML 2.0 metadata and an OpenID Connect discovery document; and Texas ScholarWorks,
  the UT Libraries DSpace repository, with a public REST API and an OAI-PMH 2.0 harvesting endpoint on the university''s own host. Its research-data archive is a tenancy rather than an operation: UT Austin publishes into a Dataverse collection on the Texas Digital Library''s shared instance, and the library discovery layer is Ex Libris Primo. Both are recorded here as relationships, not as UT Austin engineering.'
examples:
- key_count: 26
  name: University of Texas at Austin Idp Openid Configuration
  slug: university-of-texas-at-austin-idp-openid-configuration
- key_count: 6
  name: University of Texas at Austin Scholarworks Dspace Root
  slug: university-of-texas-at-austin-scholarworks-dspace-root
- key_count: 7
  name: University of Texas at Austin Tapis Systems Healthcheck
  slug: university-of-texas-at-austin-tapis-systems-healthcheck
- key_count: 2
  name: University of Texas at Austin Tdr Dataverse Collection
  slug: university-of-texas-at-austin-tdr-dataverse-collection
finops:
- has_sources: true
  method: generated
  name: University of Texas at Austin Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-texas-at-austin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-texas-at-austin.png
jsonld:
- class_count: 11
  name: University Of Texas At Austin Context
  property_count: 3
  slug: university-of-texas-at-austin-context
layout: provider
modified: '2026-08-30'
name: University of Texas at Austin
nav: Providers
network: true
overview: 'University of Texas at Austin publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Applications API, Archive transfers (Beta) API, Child Systems API, and 18 more. Tagged areas include University, Higher Education, Education, Public Research University, and United States.


  The University of Texas at Austin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Texas at Austin''s developer surface includes documentation, API reference, support, engineering blog, and 19 more developer resources.'
plans:
- name: University of Texas at Austin Plans Pricing
  plan_count: 2
  slug: university-of-texas-at-austin-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: University of Texas at Austin Rate Limits
  slug: university-of-texas-at-austin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: University of Texas at Austin API Rules
  rule_count: 71
  severity_counts:
    error: 53
    hint: 0
    info: 5
    warn: 13
  slug: university-of-texas-at-austin-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.42
  coverage:
    artifact_dirs: 24
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 62.2
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-texas-at-austin/university-of-texas-at-austin-2026-10-11T131451.png
security:
- kind: authentication
  name: University of Texas at Austin Authentication
  slug: university-of-texas-at-austin-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Texas at Austin Domain Security
  slug: university-of-texas-at-austin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-texas-at-austin
tags:
- University
- Higher Education
- Education
- Public Research University
- United States
- Texas
- Research Computing
- Identity Federation
- Institutional Repository
- Research Data
- Library
- Open Data
website: https://www.utexas.edu/
---
