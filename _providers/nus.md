---
access_model:
  confidence: high
  label: Affiliation-gated
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 3
  name: National University of Singapore Agentic Access
  operation_count: 8
  slug: nus-agentic-access
  summary_line: 8 operations · 3 human-in-the-loop
api_count: 10
apis:
- description: The API behind the NUS internal shuttle bus service — bus stops, services and arrival times across the Kent Ridge and Bukit Timah campuses. Institution-operated and live, but gated behind HTTP Basic c
  name: NUS NextBus (Internal Shuttle Bus) API
  slug: nextbus
- description: The HAL-style REST API of ScholarBank@NUS, the university's institutional repository — communities, collections, items, bitstreams and a 485-field metadata registry covering the university's scholarly
  name: ScholarBank@NUS DSpace REST API
  slug: scholarbank-rest
- description: OAI-PMH 2.0 metadata harvesting endpoint for ScholarBank@NUS, advertising twelve metadata formats including oai_dc, qdc, mods, mets, marc, etdms and uketd_dc, with an earliest datestamp of 2006-11-09.
  name: ScholarBank@NUS OAI-PMH Interface
  slug: scholarbank-oai
- description: The learning management system for NUS courses, running on Instructure's Canvas as a vanity tenant. The REST API is live and returns a structured 401 to unauthenticated callers; the LTI 1.3 tool-platf
  name: NUS Canvas LMS API
  slug: canvas
- description: 'The public WordPress REST API (wp-json) of the National University of Singapore website at blog.nus.edu.sg: the route index of the site''s content management system, catalogued as one site surface rath'
  name: National University of Singapore Website (WordPress REST)
  slug: blog-nus-edu-sg-website-wordpress-rest
- description: The only public machine-readable description of NUS course data that exists — module lists, module information, prerequisite trees, timetables and venue occupancy, published as an OpenAPI 3.0.1 docume
  name: NUSMods API (student-operated, not endorsed)
  slug: nusmods
- description: NUS is one of fourteen identity providers registered in the Singapore Access Federation, which SingAREN operates and which interfederates with eduGAIN. The entityID NUS is registered under is a Simple
  name: NUS entry in the Singapore Access Federation
  slug: sgaf
- baseURL: https://vafs.nus.edu.sg/adfs
  baseurl_source: declared
  description: OAuth 2.0 / OpenID Connect authorization and token issuance.
  name: National University of Singapore Authorization API
  slug: nus-authorization-api
- baseURL: https://vafs.nus.edu.sg/adfs
  baseurl_source: declared
  conformant_ops: 2
  description: Machine-readable metadata describing the identity service and its signing keys.
  name: National University of Singapore Discovery API
  slug: nus-discovery-api
- baseURL: https://vafs.nus.edu.sg/adfs
  baseurl_source: declared
  description: End-user claims and session termination.
  name: National University of Singapore Session API
  slug: nus-session-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/nus/capabilities/nus-capability-edges.yml
  title: National University of Singapore Business Capability Map
  type: CapabilityMap
  url: capabilities/nus-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://nus.edu.sg/
- group: other
  title: ''
  type: IdentityFederation
  url: https://vafs.nus.edu.sg/FederationMetadata/2007-06/FederationMetadata.xml
- group: other
  title: ''
  type: ResearchRepository
  url: https://scholarbank.nus.edu.sg/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://nusmods.com/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://libguides.nus.edu.sg/
- group: other
  title: ''
  type: AIPolicy
  url: https://libguides.nus.edu.sg/new2nus/acadintegrity
- group: build
  title: ''
  type: AITooling
  url: https://news.nus.edu.sg/nus-makes-ai-courses-compulsory-gives-free-access-to-chatgpt-edu/
- group: company
  title: ''
  type: Blog
  url: https://news.nus.edu.sg/
- group: company
  title: ''
  type: BlogRSS
  url: https://news.nus.edu.sg/feed/
- group: other
  title: ''
  type: SingleSignOn
  url: https://vafs.nus.edu.sg/adfs/ls/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/national-university-of-singapore/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/NUSingapore
- group: docs
  href: https://artifacts.apis.io/nus/json-schema/nus-openid-configuration-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/nus-openid-configuration-schema.json
- group: build
  href: https://artifacts.apis.io/nus/examples/index.yml
  title: ''
  type: Examples
  url: examples/index.yml
- group: design
  href: https://artifacts.apis.io/nus/rules/nus-rules.yml
  title: ''
  type: Rules
  url: rules/nus-rules.yml
- group: design
  href: https://artifacts.apis.io/nus/vocabulary/nus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nus-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nus/json-ld/nus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nus-context.jsonld
- group: auth
  href: https://artifacts.apis.io/nus/authentication/nus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nus/scopes/nus-scopes.yml
  title: ''
  type: Scopes
  url: scopes/nus-scopes.yml
- group: design
  href: https://artifacts.apis.io/nus/errors/nus-errors.yml
  title: ''
  type: Errors
  url: errors/nus-errors.yml
- group: design
  href: https://artifacts.apis.io/nus/conformance/nus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nus-conformance.yml
- group: design
  href: https://artifacts.apis.io/nus/lifecycle/nus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nus-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nus/agentic-access/nus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nus/security/nus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nus/plans/nus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nus/rate-limits/nus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nus/finops/nus-finops.yml
  title: ''
  type: FinOps
  url: finops/nus-finops.yml
- group: other
  href: https://artifacts.apis.io/nus/review.yml
  title: ''
  type: Review
  url: review.yml
- group: docs
  href: https://artifacts.apis.io/nus/ai-preferences/nus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nus/data-license/nus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nus-data-license.yml
coverage:
  detail: NUS operates real institution-owned API surfaces, but none of them can be consumed by an unaffiliated caller. The federated identity service at vafs.nus.edu.sg publishes anonymously readable OIDC and SAML metadata, yet a client_id exists only if NUS Information Technology creates one and there is no public or dynamic registration endpoint. The NUS shuttle bus API at nnextbus.nus.edu.sg answers 401 with an HTTP Basic challenge and NUS issues no public credentials for it. The api.nus.edu.sg gateway is live on an NUS-issued certificate and returns HTTP 500 on every probed path, publishing no route at all. Two secondary limits apply and are recorded rather than treated as findings about NUS - the main nus.edu.sg web estate sits behind an Imperva bot challenge that returns 200 with a JavaScript shell for every deep path, so terms-of-use, IT and library pages could not be read and are not claimed as pointers; and nusit.nus.edu.sg answered 403 to the HPC documentation path. Everything
    else that is publicly readable belongs to a platform NUS rents. This is a correct thin profile, not a failed probe - 40+ URLs were fetched successfully across nine hosts.
  evidence:
  - status: 200
    url: https://vafs.nus.edu.sg/adfs/.well-known/openid-configuration
  - status: 200
    url: https://vafs.nus.edu.sg/FederationMetadata/2007-06/FederationMetadata.xml
  - status: 200
    url: https://vafs.nus.edu.sg/adfs/discovery/keys
  - status: 401
    url: https://nnextbus.nus.edu.sg/BusStops
  - status: 500
    url: https://api.nus.edu.sg/
  - status: 500
    url: https://api.nus.edu.sg/swagger.json
  - status: 200
    url: https://scholarbank.nus.edu.sg/oai/request?verb=Identify
  - status: 200
    url: https://scholarbank.nus.edu.sg/server/api
  - status: 401
    url: https://canvas.nus.edu.sg/api/v1/accounts
  - status: 200
    url: https://canvas.nus.edu.sg/api/lti/security/jwks
  - status: 200
    url: https://blog.nus.edu.sg/wp-json/
  - status: 404
    url: https://vafs.nus.edu.sg/scim/v2/ServiceProviderConfig
  - note: soft-404 - HTML body, not an llms.txt; not credited
    status: 200
    url: https://nus.edu.sg/llms.txt
  - note: soft-404 - HTML body behind Imperva; not credited
    status: 200
    url: https://www.nus.edu.sg/robots.txt
  - note: Imperva JavaScript challenge shell, content unreadable; not claimed as a pointer
    status: 200
    url: https://nus.edu.sg/about-nus/terms-of-use
  - note: bot-challenged; research computing documentation not readable
    status: 403
    url: https://nusit.nus.edu.sg/hpc/
  - note: decommissioned in-house LMS; DNS and NUS certificate remain, host does not connect
    status: 0
    url: https://luminus.nus.edu.sg/
  reason: no-developer-program
  state: none
created: '2026-06-03'
description: 'The National University of Singapore is Singapore''s flagship public research university, ranked eighth in the QS World University Rankings 2025, and it is a near-perfect illustration of why a university is a federation of buyers rather than a producer. NUS operates exactly one substantial machine-readable API surface of its own: the federated identity service at vafs.nus.edu.sg, which publishes a live OpenID Connect discovery document, a JWKS, and signed SAML 2.0 metadata for entityID https://vafs.nus.edu.sg/adfs/services/trust, and which registers NUS as an identity provider in the Singapore Access Federation. Everything else that looks like an NUS API belongs to a platform NUS rents — ScholarBank@NUS is Atmire''s DSpace, the learning management system is Instructure''s Canvas, the blogs are CampusPress, the library guides are Springshare. NUS has an API gateway hostname at api.nus.edu.sg on a certificate issued to the university, and it returns HTTP 500 on every path. The
  campus shuttle bus API at nnextbus.nus.edu.sg is genuinely NUS''s and genuinely live, but sits behind HTTP Basic credentials the university does not issue publicly. Most strikingly, NUS''s own course vocabulary — modules, modular credits, prerequisite trees — has no public machine-readable expression from the university at all; the only OpenAPI describing NUS course data is published by NUSMods, a student organisation, from a non-NUS domain. There is no NUS developer portal, no institution-wide GitHub organisation, no public open-data portal, no llms.txt, and no self-service registration path to any NUS API.'
examples:
- key_count: 1
  name: National University of Singapore Jwks Example
  slug: nus-jwks-example
- key_count: 26
  name: National University of Singapore Openid Configuration Example
  slug: nus-openid-configuration-example
- key_count: 6
  name: National University of Singapore Scholarbank Dspace Root Example
  slug: nus-scholarbank-dspace-root-example
finops:
- has_sources: true
  method: derived
  name: National University of Singapore Finops
  primary_unit: ''
  service_category: Education
  slug: nus-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nus.png
json_schemas:
- name: NUS JSON Web Key Set
  property_count: 1
  slug: nus-jwks
- name: NUS OpenID Provider Metadata
  property_count: 26
  slug: nus-openid-configuration
jsonld:
- class_count: 3
  name: Nus Context
  property_count: 0
  slug: nus-context
layout: provider
modified: '2026-08-19'
name: National University of Singapore
nav: Providers
network: true
overview: 'National University of Singapore is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Authorization API, Discovery API, Session API, and 7 more. Tagged areas include University, Higher Education, Education, Singapore, and Research.


  The National University of Singapore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  National University of Singapore''s developer surface includes engineering blog, code examples, authentication, and 28 more developer resources.'
plans:
- name: National University of Singapore Plans Pricing
  plan_count: 2
  slug: nus-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: National University of Singapore Rate Limits
  slug: nus-rate-limits
rules:
- authorship: derived
  effective_rule_count: 11
  extends: []
  name: National University of Singapore API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 4
  slug: nus-rules
scopes:
- name: National University of Singapore Scopes
  scope_count: 9
  slug: nus-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 18.4
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.2
    catalog_earned_first_party: 16.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 11.4
    contract_quality: 28.5
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nus/nus-2026-06-20T190528.png
security:
- kind: authentication
  name: National University of Singapore Authentication
  slug: nus-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: National University of Singapore Domain Security
  slug: nus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nus
tags:
- University
- Higher Education
- Education
- Singapore
- Research
- Identity Federation
- Research Repository
- Course Catalog
- Open Access
- LMS
website: https://nus.edu.sg/
---
