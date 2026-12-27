---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: UNSW's own SAML 2.0 identity provider — a Shibboleth IdP whose entity metadata is published as a machine-readable XML document at the entityID URL and is carried in the AAF federation aggregate, which
  name: UNSW Shibboleth Identity Provider (AAF / eduGAIN)
  slug: shibboleth-idp
- description: 'The front door to UNSW''s Enterprise API Gateway, built on Microsoft Azure API Management. Cataloguing it is a statement about the gate, not about the APIs behind it: /apis returns 404, there is no sel'
  name: UNSW Enterprise Developer Portal
  slug: developer-portal
- description: 'UNSW''s learning management system, operated for UNSW by Open LMS. It is a live, conformant 1EdTech LTI 1.3 platform: the public keyset at /mod/lti/certs.php serves RS256 JWKs, the authorisation endpoi'
  name: Moodle @ UNSW (TELT) — LTI 1.3 platform
  slug: moodle-lti
- description: 'UNSW Library''s discovery layer runs on Ex Libris Primo VE. This entry records the tenancy so the relationship is visible in the catalogue; no Ex Libris specification is saved under this institution''s '
  name: UNSW Library discovery (Ex Libris Primo VE)
  slug: primo-discovery
- description: A live student-society API exposing UNSW campus buildings and teaching rooms with coordinates, capacity, school and usage type — the campus-life surface class, built by students rather than by the ins
  name: Freerooms API (DevSoc, community)
  slug: freerooms
- description: 'A scraper and public API for UNSW''s timetable site, produced by the UNSW Software Development Society. ARCHIVED BY ITS OWNER ON 2026-04-05 and now read-only. The June 2026 profile of this institution '
  name: UNSW Timetable API (DevSoc, community) — ARCHIVED
  slug: timetable-scraper
- description: 'A public API for fetching degree, specialisation and course information from the UNSW Handbook, published by the UNSW Computer Science and Engineering Society. ARCHIVED BY ITS OWNER ON 2026-04-03 and '
  name: UNSW Handbook API (CSESoc, community) — ARCHIVED
  slug: handbook-api
- baseURL: https://unsworks.unsw.edu.au/server/api
  baseurl_source: declared
  conformant_ops: 6
  description: Communities, collections, sites and the metadata registry.
  name: University of New South Wales Core API
  slug: unsw-sydney-core-api
- baseURL: https://unsworks.unsw.edu.au/server/api
  baseurl_source: declared
  conformant_ops: 1
  description: Public discovery search over repository objects.
  name: University of New South Wales Discover API
  slug: unsw-sydney-discover-api
- baseURL: https://unsworks.unsw.edu.au/oai/request
  baseurl_source: declared
  description: OAI-PMH 2.0 verbs, all exercised live against this endpoint.
  name: University of New South Wales Oai Pmh API
  slug: unsw-sydney-oai-pmh-api
- baseURL: https://unsworks.unsw.edu.au/server/api
  baseurl_source: declared
  conformant_ops: 1
  description: Service entry point and HAL link index.
  name: University of New South Wales Root API
  slug: unsw-sydney-root-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/unsw-sydney/capabilities/unsw-sydney-capability-edges.yml
  title: University of New South Wales Business Capability Map
  type: CapabilityMap
  url: capabilities/unsw-sydney-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.unsw.edu.au/
- group: docs
  title: ''
  type: Documentation
  url: https://apideveloper.unsw.edu.au/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apideveloper.unsw.edu.au/
- group: other
  title: ''
  type: ResearchRepository
  url: https://unsworks.unsw.edu.au/
- group: other
  title: ''
  type: IdentityFederation
  url: https://aaf.unsw.edu.au/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://docs.restech.unsw.edu.au/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.library.unsw.edu.au/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.handbook.unsw.edu.au/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.teaching.unsw.edu.au/ai/guidelines
- group: build
  title: ''
  type: AITooling
  url: https://www.unsw.edu.au/myit/emerging-technologies/ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unsw-edu-au
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unsw.edu.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unsw.edu.au/copyright-disclaimer
- group: operate
  title: ''
  type: Support
  url: https://www.unsw.edu.au/myit
- group: company
  title: ''
  type: Blog
  url: https://www.unsw.edu.au/newsroom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/unsw/
- group: docs
  href: https://artifacts.apis.io/unsw-sydney/openapi/_original/unsw-sydney-unsworks-dspace-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/unsw-sydney-unsworks-dspace-openapi.yml
- group: docs
  href: https://artifacts.apis.io/unsw-sydney/openapi/_original/unsw-sydney-unsworks-oai-pmh-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/unsw-sydney-unsworks-oai-pmh-openapi.yml
- group: docs
  href: https://artifacts.apis.io/unsw-sydney/json-schema/unsw-sydney-unsworks-dspace-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/unsw-sydney-unsworks-dspace-schema.json
- group: build
  href: https://artifacts.apis.io/unsw-sydney/examples/unsw-sydney-unsworks-dspace-example.json
  title: ''
  type: Examples
  url: examples/unsw-sydney-unsworks-dspace-example.json
- group: design
  href: https://artifacts.apis.io/unsw-sydney/vocabulary/unsw-sydney-unsworks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unsw-sydney-unsworks-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unsw-sydney/rules/unsw-sydney-rules.yml
  title: ''
  type: Rules
  url: rules/unsw-sydney-rules.yml
- group: auth
  href: https://artifacts.apis.io/unsw-sydney/authentication/unsw-sydney-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unsw-sydney-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unsw-sydney/scopes/unsw-sydney-scopes.yml
  title: ''
  type: Scopes
  url: scopes/unsw-sydney-scopes.yml
- group: design
  href: https://artifacts.apis.io/unsw-sydney/errors/unsw-sydney-errors.yml
  title: ''
  type: Errors
  url: errors/unsw-sydney-errors.yml
- group: design
  href: https://artifacts.apis.io/unsw-sydney/conformance/unsw-sydney-education-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unsw-sydney-education-standards-conformance.yml
- group: design
  href: https://artifacts.apis.io/unsw-sydney/lifecycle/unsw-sydney-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unsw-sydney-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unsw-sydney/json-ld/unsw-sydney-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unsw-sydney-context.jsonld
- group: auth
  href: https://artifacts.apis.io/unsw-sydney/security/unsw-sydney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unsw-sydney-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/unsw-sydney/plans/unsw-sydney-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unsw-sydney-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unsw-sydney/rate-limits/unsw-sydney-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unsw-sydney-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unsw-sydney/finops/unsw-sydney-finops.yml
  title: ''
  type: FinOps
  url: finops/unsw-sydney-finops.yml
- group: other
  href: https://artifacts.apis.io/unsw-sydney/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/unsw-sydney/terms/unsw-sydney-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unsw-sydney-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unsw-sydney/privacy/unsw-sydney-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unsw-sydney-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/unsw-sydney/data-license/unsw-sydney-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unsw-sydney-data-license.yml
coverage:
  detail: 'UNSW''s one substantial institution-operated API platform — the Enterprise API Gateway behind apideveloper.unsw.edu.au — cannot be read without authorisation, and authorisation is granted only through a manual request process that can require a data sharing agreement or a manager''s approval. The catalogue path returns 404 unauthenticated, no gateway base URL is published anywhere on the portal, and the portal itself states that even authorised consumers cannot exercise APIs from within it. So the count, shape, versioning and lifecycle of UNSW''s enterprise APIs are unknowable from outside, and this profile asserts nothing about them. What could be read was read completely: the UNSWorks DSpace REST API, its OAI-PMH endpoint and the UNSW Shibboleth IdP metadata were all probed live and are fully covered. Nothing here was blocked by bot protection, and the thinness of this profile is a fact about UNSW''s publishing posture, not a gap in the sweep. UNSW operates no open data portal
    (data.unsw.edu.au redirects to an information-governance page), publishes no OpenAPI, no status page, no changelog and no security.txt, and its research-data toolkit sits behind a Microsoft tenant login.'
  evidence:
  - status: 200
    url: https://apideveloper.unsw.edu.au/
  - status: 200
    url: https://apideveloper.unsw.edu.au/getting-started
  - status: 404
    url: https://apideveloper.unsw.edu.au/apis
  - status: 200
    url: https://apideveloper.unsw.edu.au/signin
  - status: 200
    url: https://unsworks.unsw.edu.au/server/api
  - status: 200
    url: https://unsworks.unsw.edu.au/server/api/discover/search/objects?size=1
  - status: 401
    url: https://unsworks.unsw.edu.au/server/api/core/items?size=1
  - status: 200
    url: https://unsworks.unsw.edu.au/oai/request?verb=Identify
  - status: 200
    url: https://unsworks.unsw.edu.au/oai/request?verb=ListMetadataFormats
  - status: 200
    url: https://aaf.unsw.edu.au/idp/shibboleth
  - status: 200
    url: https://md.aaf.edu.au/aaf-metadata.xml
  - status: 200
    url: https://moodle.telt.unsw.edu.au/mod/lti/certs.php
  - status: 200
    url: https://freerooms.devsoc.app/api/buildings
  - status: 502
    url: https://api.unsw.edu.au/
  - note: Redirects to https://www.unsw.edu.au/information-governance — not an open data portal.
    status: 200
    url: https://data.unsw.edu.au/
  - status: 404
    url: https://www.unsw.edu.au/llms.txt
  - status: 404
    url: https://www.unsw.edu.au/.well-known/security.txt
  - note: NXDOMAIN — retired 2021.
    status: 0
    url: https://resdata.unsw.edu.au/
  reason: gated_developer_portal
  state: gated
created: '2026-06-03'
description: 'The University of New South Wales (UNSW Sydney) is a public research university in Sydney, Australia, and a member of the Group of Eight. Like almost every institution, UNSW is a federation of buyers rather than an API producer, and its programmable footprint has to be read that way. The one substantial platform UNSW runs itself — the Enterprise API Gateway and Developer Portal on Microsoft Azure API Management at apideveloper.unsw.edu.au — is completely gated: onboarding is request-based, the API catalogue is invisible before sign-in, no base URL is disclosed, and the portal states outright that consumers cannot exercise APIs in the portal. The surfaces a member of the public can actually read are three, and all three are institution- operated: the UNSWorks institutional repository REST API (DSpace 7.0, anonymous discovery search, authenticated item browse), its OAI-PMH 2.0 harvesting endpoint exposing twelve metadata formats back to 2007, and the UNSW Shibboleth identity
  provider whose SAML 2.0 entity metadata is published under the institution''s own domain and registered in the Australian Access Federation. Everything else is a tenancy on someone else''s platform — an Ex Libris Primo library discovery view, a vendor-hosted Moodle that is a conformant LTI 1.3 platform, a Microsoft Power Apps research-data toolkit — or student-society work on non-institution domains. UNSW publishes no OpenAPI, no open data portal, no status page, no changelog and no API governance ruleset.'
examples:
- key_count: 2
  name: University of New South Wales Moodle Lti Jwks Example
  slug: unsw-sydney-moodle-lti-jwks-example
- key_count: 5
  name: University of New South Wales Unsworks Dspace Example
  slug: unsw-sydney-unsworks-dspace-example
finops:
- has_sources: true
  method: generated
  name: University of New South Wales Finops
  primary_unit: ''
  service_category: Education
  slug: unsw-sydney-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unsw-sydney.png
json_schemas:
- name: UNSWorks Repository DSpace 7.0 REST payloads
  property_count: 0
  slug: unsw-sydney-unsworks-dspace
jsonld:
- class_count: 19
  name: Unsw Sydney Context
  property_count: 5
  slug: unsw-sydney-context
layout: provider
modified: '2026-09-16'
name: University of New South Wales
nav: Providers
network: true
overview: 'University of New South Wales publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Core API, Discover API, Oai Pmh API, and 8 more. Tagged areas include University, Higher Education, Education, Research, and Australia.


  The University of New South Wales catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of New South Wales'' developer surface includes documentation, support, engineering blog, code examples, authentication, and 32 more developer resources.'
plans:
- name: University of New South Wales Plans Pricing
  plan_count: 2
  slug: unsw-sydney-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: University of New South Wales Rate Limits
  slug: unsw-sydney-rate-limits
rules:
- authorship: generated
  effective_rule_count: 0
  extends: []
  name: University of New South Wales API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: unsw-sydney-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 41.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.33
  coverage:
    artifact_dirs: 27
    catalog_earned: 50.5
    catalog_earned_first_party: 5.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 15.2
    contract_quality: 68.9
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 42.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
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
screenshot: https://apis.io/screenshots/unsw-sydney/unsw-sydney-2026-06-20T200413.png
security:
- kind: authentication
  name: University of New South Wales Authentication
  slug: unsw-sydney-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of New South Wales Domain Security
  slug: unsw-sydney-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unsw-sydney
tags:
- University
- Higher Education
- Education
- Research
- Australia
- Group of Eight
- Sydney
- Research Repository
- Identity Federation
- Course Catalog
- Library
- Open Repository
website: https://www.unsw.edu.au/
---
