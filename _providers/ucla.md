---
access_model:
  confidence: high
  label: Affiliation-gated
  onboarding: unknown
  pricing: free
  public: false
  source:
  - authentication
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of California, Los Angeles Agentic Access
  operation_count: 91
  slug: ucla-agentic-access
  summary_line: 91 operations
api_count: 7
apis:
- description: UCLA's own Shibboleth identity provider and the most complete machine-readable artifact the university publishes. Registered by InCommon under entityID urn:mace:incommon:ucla.edu, signed with RSA-SHA2
  name: UCLA Shibboleth Identity Provider (InCommon)
  slug: identity
- description: UCLA Library self-hosts a Cantaloupe 5.0.5 image server exposing both IIIF Image API 2.x and 3.0 endpoints for its digital collections. Institution-operated on UCLA's own AWS infrastructure under a UC
  name: UCLA Library IIIF Image Service
  slug: library-iiif
- description: UCLA Library's digital collections platform, institution-hosted on a UCLA IP under a UCLA-issued certificate and developed in the open by the UCLA Library engineering organisation. Recorded as a relat
  name: UCLA Library Digital Collections
  slug: digital-collections
- description: UCLA's research data repository, running open-source Dataverse on a UCLA-owned host under a UCLA-issued certificate with no vendor CNAME - which distinguishes it from the Figshare and Elsevier Pure te
  name: UCLA Dataverse
  slug: dataverse
- description: UCLA's learning management system. The brand, the courses, the learners and the subdomain are UCLA's; the REST API, the LTI 1.3 implementation, the key rotation and the contract are Instructure's, and
  name: BruinLearn (Canvas LMS)
  slug: bruinlearn
- baseURL: https://api.ucla.edu/sis
  baseurl_source: declared
  description: The Class Sections API from University of California, Los Angeles — 2 operation(s) for class sections.
  name: University of California, Los Angeles Class Sections API
  slug: ucla-class-sections-api
- baseURL: https://api.ucla.edu/sis
  baseurl_source: declared
  description: The Classes API from University of California, Los Angeles — 4 operation(s) for classes.
  name: University of California, Los Angeles Classes API
  slug: ucla-classes-api
- baseURL: https://api.ucla.edu/sis
  baseurl_source: declared
  description: The Courses API from University of California, Los Angeles — 5 operation(s) for courses.
  name: University of California, Los Angeles Courses API
  slug: ucla-courses-api
- baseURL: https://api.ucla.edu/sis
  baseurl_source: declared
  description: The Dictionary API from University of California, Los Angeles — 61 operation(s) for dictionary.
  name: University of California, Los Angeles Dictionary API
  slug: ucla-dictionary-api
- baseURL: https://api.ucla.edu/sis
  baseurl_source: declared
  description: The GE Foundations API from University of California, Los Angeles — 2 operation(s) for ge foundations.
  name: University of California, Los Angeles GE Foundations API
  slug: ucla-ge-foundations-api
- baseURL: https://api.ucla.edu/sis
  baseurl_source: declared
  description: The Infrastructure API from University of California, Los Angeles — 1 operation(s) for infrastructure.
  name: University of California, Los Angeles Infrastructure API
  slug: ucla-infrastructure-api
- baseURL: https://api.ucla.edu/sis
  baseurl_source: declared
  description: The MyUCLA API from University of California, Los Angeles — 1 operation(s) for myucla.
  name: University of California, Los Angeles My UCLA API
  slug: ucla-myucla-api
- baseURL: https://api.ucla.edu/sis
  baseurl_source: declared
  description: The Production Calendar Jobs API from University of California, Los Angeles — 1 operation(s) for production calendar jobs.
  name: University of California, Los Angeles Production Calendar Jobs API
  slug: ucla-production-calendar-jobs-api
- baseURL: https://api.ucla.edu
  baseurl_source: contract
  description: The Weather API from University of California, Los Angeles — 14 operation(s) for weather.
  name: University of California, Los Angeles Weather API
  slug: ucla-weather-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/ucla/capabilities/ucla-capability-edges.yml
  title: University of California, Los Angeles Business Capability Map
  type: CapabilityMap
  url: capabilities/ucla-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ucla.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.api.ucla.edu/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.api.ucla.edu/api-catalog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.api.ucla.edu/ucla-help
- group: operate
  title: ''
  type: Support
  url: https://developer.api.ucla.edu/ucla-help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ucla.edu/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compliance.ucla.edu/privacy
- group: other
  title: ''
  type: Accessibility
  url: https://www.ucla.edu/accessibility
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ucla
- group: build
  title: ''
  type: GitHub
  url: https://github.com/UCLALibrary
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/ucla/
- group: company
  title: ''
  type: Blog
  url: https://newsroom.ucla.edu/
- group: company
  title: ''
  type: BlogRSS
  url: https://newsroom.ucla.edu/rss.xml
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Aucla.edu
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.registrar.ucla.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.library.ucla.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://dataverse.ucla.edu/
- group: other
  title: ''
  type: ResearchComputing
  url: https://oarc.ucla.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://dts.ucla.edu/initiatives/ai/ai-use-policy-guide
- group: build
  title: ''
  type: AITooling
  url: https://dts.ucla.edu/initiatives/ai/guiding-principles-responsible-use
- group: docs
  href: https://artifacts.apis.io/ucla/openapi/_original/ucla-sis-dictionary-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/ucla-sis-dictionary-openapi.yml
- group: docs
  href: https://artifacts.apis.io/ucla/json-schema/ucla-sis-dictionary-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/ucla-sis-dictionary-schemas.json
- group: build
  href: https://artifacts.apis.io/ucla/examples/index.yml
  title: ''
  type: Examples
  url: examples/index.yml
- group: design
  href: https://artifacts.apis.io/ucla/rules/ucla-rules.yml
  title: ''
  type: Rules
  url: rules/ucla-rules.yml
- group: design
  href: https://artifacts.apis.io/ucla/vocabulary/ucla-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ucla-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ucla/json-ld/ucla-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ucla-context.jsonld
- group: auth
  href: https://artifacts.apis.io/ucla/authentication/ucla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ucla-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ucla/scopes/ucla-scopes.yml
  title: ''
  type: Scopes
  url: scopes/ucla-scopes.yml
- group: design
  href: https://artifacts.apis.io/ucla/errors/ucla-errors.yml
  title: ''
  type: Errors
  url: errors/ucla-errors.yml
- group: design
  href: https://artifacts.apis.io/ucla/conformance/ucla-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ucla-conformance.yml
- group: design
  href: https://artifacts.apis.io/ucla/lifecycle/ucla-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ucla-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ucla/agentic-access/ucla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ucla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ucla/security/ucla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ucla-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ucla/plans/ucla-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ucla-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ucla/rate-limits/ucla-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ucla-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ucla/finops/ucla-finops.yml
  title: ''
  type: FinOps
  url: finops/ucla-finops.yml
- group: other
  href: https://artifacts.apis.io/ucla/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/ucla/terms/ucla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ucla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ucla/eligibility/ucla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ucla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ucla/ai-preferences/ucla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ucla-ai-preferences.yml
coverage:
  detail: UCLA is the strongest institution-operated API program measured in this cohort so far and it is still not consumable. Seven real OpenAPI contracts covering 91 operations are anonymously downloadable from the developer portal, and every route they describe is live on UCLA's own Apigee gateway - a documented SIS path returns 401 with oauth.v2.InvalidAccessToken and a conformant RFC 6750 Bearer challenge, which proves the contracts describe real endpoints. But a credential exists only after a developer signs in with a UCLA logon, creates an App, selects an API Product and a campus unit approves the request. There is no public registration, no sandbox, no trial key. The portal states plainly that most APIs are only visible after log on, so the eight catalogued products are a subset of an unknown whole. Two secondary limits are recorded rather than treated as findings about UCLA - dataverse.ucla.edu and digital.library.ucla.edu both answer 200 with an Anubis proof-of-work bot challenge
    on every path, so OAI-PMH, Dataverse version and DOI prefix could not be read and are not claimed; and UCLA Library's Cantaloupe IIIF server answers 403 with a stack trace for every identifier including a deliberate nonsense control, so no manifest could be retrieved. This is a correct gated profile, not a failed probe - roughly 60 URLs were fetched successfully across 15 hosts, including 7 contracts, signed federation metadata and 3 live error surfaces.
  evidence:
  - note: Eight API products listed; three of them (51, 346, 1446) were absent from the June profile.
    status: 200
    url: https://developer.api.ucla.edu/api-catalog
  - status: 200
    url: https://developer.api.ucla.edu/sites/default/files/apidoc_specs/classes_v1_4.json
  - status: 200
    url: https://developer.api.ucla.edu/sites/default/files/apidoc_specs/courses_v1%20%281%29_0.json
  - status: 200
    url: https://developer.api.ucla.edu/sites/default/files/apidoc_specs/dictionary_v1%20%281%29.json
  - status: 200
    url: https://developer.api.ucla.edu/sites/default/files/apidoc_specs/productioncalendarjobs_v1_0.json
  - status: 200
    url: https://developer.api.ucla.edu/sites/default/files/apidoc_specs/_infrastructure_verifyconnectivity_v1.json
  - status: 200
    url: https://developer.api.ucla.edu/sites/default/files/apidoc_specs/_myucla_menudata_v1.json
  - status: 200
    url: https://developer.api.ucla.edu/sites/default/files/apidoc_specs/UCLAWeather_3.yaml
  - note: oauth.v2.InvalidAccessToken with an RFC 6750 Bearer challenge; the gateway is live and enforcing.
    status: 401
    url: https://api.ucla.edu/sis/dictionary/buildings/v1
  - status: 401
    url: https://api.ucla.edu/weather/api
  - status: 200
    url: https://api.ucla.edu/oauth/client_credential/accesstoken
  - note: Plain-text "Unauthorized by UCLA API Gateway. Invalid Config Data" on every unrouted path; should be 404.
    status: 500
    url: https://api.ucla.edu/nonexistentpath
  - note: QA returns a structured ApplicationNotFound fault where production returns a 500.
    status: 404
    url: https://qa.api.ucla.edu/
  - note: Signed SAML metadata for UCLA's own Shibboleth IdP; REFEDS R&S and SIRTFI.
    status: 200
    url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Aucla.edu
  - status: 200
    url: https://met.refeds.org/met/entity/urn:mace:incommon:ucla.edu/
  - note: Tenant surface — Instructure Canvas on a UCLA vanity subdomain.
    status: 200
    url: https://bruinlearn.ucla.edu/api/lti/security/jwks
  - status: 401
    url: https://bruinlearn.ucla.edu/api/v1/accounts
  - note: Anubis bot-challenge body, not a Dataverse response; unreadable, not credited.
    status: 200
    url: https://dataverse.ucla.edu/api/info/version
  - note: Anubis bot-challenge body; OAI-PMH conformance neither confirmed nor denied.
    status: 200
    url: https://dataverse.ucla.edu/oai?verb=Identify
  - note: Anubis bot-challenge body; not credited.
    status: 200
    url: https://digital.library.ucla.edu/catalog/oai?verb=Identify
  - note: Cantaloupe 5.0.5 landing page; IIIF Image API 2.x and 3.0 endpoints advertised.
    status: 200
    url: https://iiif.library.ucla.edu/
  - note: Negative control. Identical stack-trace body to a plausible real identifier, so a 403 here is never evidence an object exists. Also leaks the private S3 bucket name.
    status: 403
    url: https://iiif.library.ucla.edu/iiif/2/bogus-identifier/info.json
  - status: 500
    url: https://api.ucla.edu/
  - note: Does not resolve; UCLA operates no open-data portal at the conventional hostname.
    status: 0
    url: https://data.ucla.edu/
  - note: Pilot portal recorded in the June 2026 profile still does not resolve from outside campus.
    status: 0
    url: https://developer-pilot.api.ucla.edu/
  - note: Referenced by info.description in UCLA's own Weather contract. Resolves in DNS but accepts no connection; dead pointer, removed rather than carried.
    status: 0
    url: https://weather.atmos.ucla.edu/
  - status: 404
    url: https://www.ucla.edu/llms.txt
  - status: 404
    url: https://developer.api.ucla.edu/.well-known/security.txt
  - note: UC systemwide repository operated by the California Digital Library. ListSets returns a single set, "everything", with no UCLA-specific set, so nothing here is attributable to UCLA and no entry is recorded for it.
    status: 200
    url: https://escholarship.org/oai?verb=ListSets
  - note: Soft-404 — redirects to the dts.ucla.edu homepage; not claimed as a pointer.
    status: 200
    url: https://it.ucla.edu/privacy
  reason: approval_required_no_self_service
  state: gated
created: '2026-06-03'
description: 'The University of California, Los Angeles is a public land-grant research university in the University of California system, ranked 29th in the QS World University Rankings, and it is one of the few institutions in this cohort that genuinely runs a central API program rather than renting one. UCLA operates its own API gateway at api.ucla.edu, fronted by Apigee under a certificate issued to the university, and a Drupal/Apigee developer portal at developer.api.ucla.edu that catalogues eight API products. Seven of those products publish a real machine-readable contract, anonymously downloadable, and all seven describe routes on UCLA''s own gateway - six Swagger 2.0 contracts covering the student information system (classes, class sections, courses, GE foundations, a 61-operation Registrar data dictionary, the mainframe production calendar, a connectivity health check and the MyUCLA portal menu) plus one OpenAPI 3.0.3 contract for a campus weather station. Ninety-one operations
  in total, every one of them a read. UCLA also runs its own Shibboleth identity provider, registered by InCommon under entityID urn:mace:incommon:ucla.edu with REFEDS Research & Scholarship and SIRTFI certification - the most complete machine-readable artifact the university publishes, and the one no API catalogue had looked at. UCLA Library self-hosts a Cantaloupe IIIF image server, a Hyrax digital collections platform and a Dataverse instance, all on ucla.edu hosts under UCLA''s own TLS certificates. What UCLA does not have is any way in: every credential requires a UCLA logon and a human approval, there is no self-service path, no status page, no changelog, no llms.txt, no machine-readable catalog index, and no rate-limit or error documentation. The learning management system, BruinLearn, is Instructure Canvas on a vanity subdomain and is recorded as a tenant relationship rather than as UCLA engineering.'
examples:
- key_count: 1
  name: University of California, Los Angeles Apigee Invalid Token Error
  slug: ucla-apigee-invalid-token-error
- key_count: 1
  name: University of California, Los Angeles Bruinlearn Lti Jwks
  slug: ucla-bruinlearn-lti-jwks
finops:
- has_sources: true
  method: generated
  name: University of California, Los Angeles Finops
  primary_unit: ''
  service_category: Education
  slug: ucla-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ucla.png
json_schemas:
- name: UCLA myUCLA menu data — schemas in use
  property_count: 0
  slug: ucla-myucla-menu-data-schemas
- name: UCLA sis classes — schemas in use
  property_count: 0
  slug: ucla-sis-classes-schemas
- name: UCLA sis courses — schemas in use
  property_count: 0
  slug: ucla-sis-courses-schemas
- name: UCLA sis dictionary — schemas in use
  property_count: 0
  slug: ucla-sis-dictionary-schemas
- name: UCLA sis production calendar jobs — schemas in use
  property_count: 0
  slug: ucla-sis-production-calendar-jobs-schemas
- name: UCLA sis verify connectivity — schemas in use
  property_count: 0
  slug: ucla-sis-verify-connectivity-schemas
- name: UCLA weather — schemas in use
  property_count: 0
  slug: ucla-weather-schemas
jsonld:
- class_count: 31
  name: Ucla Context
  property_count: 4
  slug: ucla-context
layout: provider
modified: '2026-09-16'
name: University of California, Los Angeles
nav: Providers
network: true
overview: 'University of California, Los Angeles publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Class Sections API, Classes API, Courses API, and 11 more. Tagged areas include University, Higher Education, Education, United States, and California.


  The University of California, Los Angeles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of California, Los Angeles'' developer surface includes API reference, documentation, support, GitHub presence, engineering blog, code examples, authentication, and 34 more developer resources.'
plans:
- name: University of California, Los Angeles Plans Pricing
  plan_count: 2
  slug: ucla-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: University of California, Los Angeles Rate Limits
  slug: ucla-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: University of California, Los Angeles API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: ucla-rules
scopes:
- name: University of California, Los Angeles Scopes
  scope_count: 2
  slug: ucla-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 18.4
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.29
  coverage:
    artifact_dirs: 30
    catalog_earned: 62.3
    catalog_earned_first_party: 0.0
    catalog_gap: 52.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 3.8
    contract_quality: 63.2
    developer_ergonomics: 44.2
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ucla/ucla-2026-06-20T195941.png
security:
- kind: authentication
  name: University of California, Los Angeles Authentication
  slug: ucla-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: University of California, Los Angeles Domain Security
  slug: ucla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ucla
tags:
- University
- Higher Education
- Education
- United States
- California
- UC System
- Public Research University
- Course Catalog
- Student Information
- Identity Federation
- Research Repository
- Library
- IIIF
- Campus Life
website: https://www.ucla.edu/
---
