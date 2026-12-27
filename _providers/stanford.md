---
access_model:
  confidence: high
  label: Mixed — open library data, gated administrative and AI surfaces
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - authentication/stanford-authentication.yml
  trial: false
  try_now: false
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Persistent URLs into the Stanford Digital Repository. GET /{druid} returns HTML, /{druid}.xml returns the cocina publicObject document, /{druid}.mods returns MODS 3.7. Open, no credential. Verified li
  name: Stanford Libraries PURL API
  slug: library-purl
- description: IIIF Presentation (v2.1 stable, v3 alpha) and Image v2 APIs over the Stanford Digital Repository. Manifests served from purl.stanford.edu, image tiles from stacks.stanford.edu. Open, no credential. Ma
  name: Stanford Libraries IIIF API
  slug: library-iiif
- description: Operating hours for 24 Stanford library locations, answered as a JSON:API document at library-hours.stanford.edu/libraries.json. Open, no credential. Verified live 2026-08-19.
  name: Stanford Libraries Library Hours API
  slug: library-hours
- description: File and image delivery for Stanford Digital Repository content, served from stacks.stanford.edu. Documentation verified live 2026-08-19; access to individual files follows each object's rights statem
  name: Stanford Libraries Digital Stacks API
  slug: library-digital-stacks
- description: oEmbed-style service returning an embeddable viewer for a Stanford Digital Repository object. Documentation verified live 2026-08-19.
  name: Stanford Libraries Embed API
  slug: library-embed
- description: The Registrar's course catalog, queryable as XML by appending view=xml-20140630 to a search. Open, no credential, and the largest genuinely public dataset Stanford serves — a single department query r
  name: ExploreCourses course-data XML query interface
  slug: explorecourses
- description: Signed Shibboleth SAML 2.0 identity-provider metadata, entityID https://idp.stanford.edu/, valid until 2027-08-16. Declares an IDPSSODescriptor, three SSO bindings (HTTP-POST, HTTP-POST-SimpleSign, HT
  name: Stanford Identity Provider — SAML 2.0 metadata
  slug: idp-saml
- description: Direct API access to the large language models hosted in Stanford's own cloud infrastructure behind the AI Playground, for faculty, staff and students building their own AI applications. Keyed per API
  name: Stanford AI API Gateway
  slug: ai-api-gateway
- description: 'University IT''s Registry web services — Account, Person, Student, CourseClass, Privilege and Workgroup — over Stanford''s consolidated system of record. Documented publicly but gated: access requires a'
  name: MaIS Registry APIs
  slug: mais-registry
- description: API over the Community Academic Profiles directory (18,000+ faculty, students, postdocs and staff). The interactive console at cap.stanford.edu/cap-api/console redirects to authentication; credentials
  name: CAP / Stanford Profiles API
  slug: cap-profiles
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: The About API from Stanford University — 1 operation(s) for about.
  name: Stanford University About API
  slug: stanford-about-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Authenticate the user
  name: Stanford University Authentication API
  slug: stanford-authentication-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Add and update Moabs in the catalog
  name: Stanford University Catalog API
  slug: stanford-catalog-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Operations about events
  name: Stanford University Events API
  slug: stanford-events-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: upload binary files
  name: Stanford University Files API
  slug: stanford-files-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Identifier operations
  name: Stanford University Identifiers API
  slug: stanford-identifiers-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Integrations with other Systems
  name: Stanford University Integrations API
  slug: stanford-integrations-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Operations involving background jobs
  name: Stanford University Jobs API
  slug: stanford-jobs-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Legacy endpoints
  name: Stanford University Legacy API
  slug: stanford-legacy-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Digital Repository Objects
  name: Stanford University Metadata API
  slug: stanford-metadata-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Digital Repository Objects
  name: Stanford University Objects API
  slug: stanford-objects-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Operations about release tags
  name: Stanford University Release Tags API
  slug: stanford-release-tags-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Tags
  name: Stanford University Tags API
  slug: stanford-tags-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Operations about object versions
  name: Stanford University Versions API
  slug: stanford-versions-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Operations about workflows
  name: Stanford University Workflows API
  slug: stanford-workflows-api
- baseURL: https://purl.stanford.edu
  baseurl_source: declared
  description: Operations about workspaces
  name: Stanford University Workspaces API
  slug: stanford-workspaces-api
artifact_total: 42
common:
- group: commercial
  title: GPL-2.0
  type: License
  url: https://github.com/SU-SWS/cap-api/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.stanford.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://uit.stanford.edu/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.library.stanford.edu/
- group: docs
  title: ''
  type: Documentation
  url: https://uit.stanford.edu/developers/apis
- group: learn
  title: ''
  type: CourseCatalog
  url: https://explorecourses.stanford.edu/about
- group: other
  title: ''
  type: ResearchRepository
  url: https://purl.stanford.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://searchworks.stanford.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.stanford.edu/metadata.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://srcc.stanford.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://uit.stanford.edu/security/responsibleai
- group: build
  title: ''
  type: AITooling
  url: https://uit.stanford.edu/ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sul-dlss
- group: build
  title: ''
  type: GitHub
  url: https://github.com/SU-SWS
- group: auth
  title: ''
  type: Authentication
  url: https://login.stanford.edu/
- group: operate
  title: ''
  type: Status
  url: https://library-status.stanford.edu/
- group: operate
  title: ''
  type: Support
  url: https://stanford.service-now.com/it_services?id=get_help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stanford.edu/site/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stanford.edu/site/privacy/
- group: auth
  title: ''
  type: SecurityContact
  url: https://uit.stanford.edu/security/report-incident
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/stanford-university/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Stanford
- group: auth
  href: https://artifacts.apis.io/stanford/security/stanford-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stanford-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stanford/security/stanford-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stanford-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stanford/authentication/stanford-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stanford-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stanford/scopes/stanford-scopes.yml
  title: ''
  type: Scopes
  url: scopes/stanford-scopes.yml
- group: design
  href: https://artifacts.apis.io/stanford/errors/stanford-errors.yml
  title: ''
  type: Errors
  url: errors/stanford-errors.yml
- group: design
  href: https://artifacts.apis.io/stanford/conformance/stanford-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stanford-conformance.yml
- group: design
  href: https://artifacts.apis.io/stanford/lifecycle/stanford-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stanford-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stanford/vocabulary/stanford-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stanford-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stanford/rules/stanford-rules.yml
  title: ''
  type: Rules
  url: rules/stanford-rules.yml
- group: design
  href: https://artifacts.apis.io/stanford/json-ld/stanford-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stanford-context.jsonld
- group: build
  href: https://artifacts.apis.io/stanford/examples/index.yml
  title: ''
  type: Examples
  url: examples/index.yml
- group: commercial
  href: https://artifacts.apis.io/stanford/plans/stanford-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stanford-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stanford/rate-limits/stanford-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stanford-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stanford/finops/stanford-finops.yml
  title: ''
  type: FinOps
  url: finops/stanford-finops.yml
- group: other
  href: https://artifacts.apis.io/stanford/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/stanford/terms/stanford-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stanford-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stanford/privacy/stanford-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stanford-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stanford/compliance/stanford-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stanford-compliance.yml
- group: other
  href: https://artifacts.apis.io/stanford/eligibility/stanford-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stanford-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/stanford/data-license/stanford-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stanford-data-license.yml
created: '2026-06-03'
description: 'Stanford University is a private research university in Stanford, California. Unusually for a higher-education institution, essentially its entire programmable footprint is genuinely institution-operated rather than a vendor tenancy: every surface listed here runs on a stanford.edu host. Stanford Libraries (SUL-DLSS) publishes five first-party OpenAPI contracts for the Stanford Digital Repository — SDR, DOR Services, Technical Metadata, Preservation Catalog and SURI, 76 operations, Apache 2.0, on its own GitHub org — though the services themselves sit on the internal network. Public and open without credentials are PURL (XML/MODS/IIIF Presentation 2.1 off purl.stanford.edu), the Library Hours JSON:API, and the Registrar''s ExploreCourses XML query interface, which reports its own deprecation in every response body. University IT runs the certificate-gated MaIS Registry web services (Account, Person, Student, CourseClass, Privilege, Workgroup) and a metered AI API Gateway keyed
  to a Stanford billing account. Stanford also publishes signed Shibboleth SAML 2.0 identity-provider metadata at idp.stanford.edu — machine-readable identity federation that most universities never get catalogued. What is missing is equally clear: no OAI-PMH provider was found on any Stanford host, no institution-operated open-data portal, no OAuth scopes, no contact or terms in any contract, no examples on any of the 76 operations, and no unified developer portal spanning the Libraries and University IT surfaces.'
examples:
- key_count: 7
  name: Stanford University Embed Oembed Example
  slug: stanford-embed-oembed-example
- key_count: 7
  name: Stanford University Iiif Manifest Example
  slug: stanford-iiif-manifest-example
- key_count: 7
  name: Stanford University Library Hours Example
  slug: stanford-library-hours-example
finops:
- has_sources: true
  method: generated
  name: Stanford University Finops
  primary_unit: ''
  service_category: Education
  slug: stanford-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stanford.png
json_schemas:
- name: DOR Services API — component schemas
  property_count: 0
  slug: stanford-dor-services-api-schemas
- name: Preservation Catalog HTTP API — component schemas
  property_count: 0
  slug: stanford-preservation-catalog-api-schemas
- name: SDR API — component schemas
  property_count: 0
  slug: stanford-sdr-api-schemas
- name: SURI API — component schemas
  property_count: 0
  slug: stanford-suri-api-schemas
- name: Technical Metadata API — component schemas
  property_count: 0
  slug: stanford-technical-metadata-api-schemas
jsonld:
- class_count: 30
  name: Stanford Context
  property_count: 5
  slug: stanford-context
layout: provider
modified: '2026-08-19'
name: Stanford University
nav: Providers
network: true
overview: 'Stanford University publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including About API, Authentication API, Catalog API, and 23 more. Tagged areas include University, Higher Education, Education, Research, and United States.


  The Stanford University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stanford University''s developer surface includes API reference, documentation, GitHub presence, authentication, status page, support, code examples, and 35 more developer resources.'
plans:
- name: Stanford University Plans Pricing
  plan_count: 2
  slug: stanford-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Stanford University Rate Limits
  slug: stanford-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: Stanford University API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: stanford-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 18.4
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.3
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 3.8
    contract_quality: 70.0
    developer_ergonomics: 47.7
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 46.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stanford/stanford-2026-06-20T194502.png
security:
- kind: authentication
  name: Stanford University Authentication
  slug: stanford-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Stanford University Domain Security
  slug: stanford-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Stanford University Trust Center
  slug: stanford-trust-center
  summary_line: HIPAA, GDPR
slug: stanford
tags:
- University
- Higher Education
- Education
- Research
- United States
- California
- Private Research University
- Association of American Universities
- Research Repository
- Course Catalog
- Identity Federation
- Library
- Digital Repository
- Artificial Intelligence
- IIIF
website: https://www.stanford.edu/
---
