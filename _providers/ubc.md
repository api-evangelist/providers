---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: documented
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 176
  human_in_the_loop: 5
  name: University of British Columbia Agentic Access
  operation_count: 383
  slug: ubc-agentic-access
  summary_line: 383 operations · 176 acting · 5 human-in-the-loop
api_count: 2
apis:
- description: 'IIIF Presentation manifests for Open Collections items, served from UBC Library''s own host. Verified live 2026-08-19: a 10,560-byte JSON manifest returned for an item in the UBC Archives Photograph Co'
  name: UBC Library Open Collections IIIF Presentation API
  slug: open-collections-iiif
- baseURL: https://abacus.library.ubc.ca
  baseurl_source: declared
  description: The REST API of Abacus, UBC Library's research-data repository, running Dataverse 5.9 on UBC's own infrastructure at abacus.library.ubc.ca. UBC operates the deployment and the data is UBC's and its BC
  name: UBC Library Abacus Dataverse API
  phrasing_intents:
  - id: datafileBundle
    intent: Download a datafile bundle
    question: How do I download all files of a dataset as a bundle?
  - id: datafile
    intent: Download a single datafile
    question: How do I download a single datafile from Abacus by its ID?
  - id: listDatafileMetadataAux
    intent: List auxiliary metadata for a datafile
    question: What auxiliary metadata is stored for a datafile?
  - id: downloadAuxiliaryFile
    intent: Download an auxiliary file version
    question: How do I download a specific version of an auxiliary file?
  - id: saveAuxiliaryFileWithVersion
    intent: Save an auxiliary file version
    question: How do I upload a new version of an auxiliary file?
  - id: deleteAuxiliaryFileWithVersion
    intent: Delete an auxiliary file version
    question: How do I remove an old auxiliary file version?
  - id: listDatafileMetadataAuxByOrigin
    intent: List auxiliary metadata by origin
    question: Which auxiliary metadata entries for a file come from a given origin?
  - id: tabularDatafileMetadata
    intent: Get tabular datafile metadata
    question: What metadata is stored for a tabular datafile?
  phrasing_ops: 22
  slug: abacus-dataverse
- description: 'A working OAI-PMH 2.0 archive on UBC Library''s own host. Verified live 2026-08-19: verb=Identify returns repositoryName "Abacus Data Network Dataverse OAI Archive", adminEmail abacus-support@lists.ubc'
  name: Abacus OAI-PMH Metadata Harvesting Endpoint
  slug: abacus-oai-pmh
- description: UBC's own SAML 2.0 identity provider metadata, entityID https://authentication.ubc.ca, asserting the ubc.ca scope. Institution-operated by definition — no vendor can publish this on UBC's behalf — and
  name: UBC Shibboleth Identity Provider Metadata
  slug: shibboleth-idp
- description: 'UBC''s enterprise API gateway, run by the Office of the CIO''s Integration Enablement Centre against the University Data Model. The host is real and answers — api.ubc.ca returns a flat nginx 403 to any '
  name: UBC Integration Enablement Centre API Gateway
  slug: iec-api-gateway
- description: Machine-readable service status for UBC IT at status.it.ubc.ca, on UBC's own hostname but CNAMEd to stspg-customer.com — UBC's tenant of Atlassian Statuspage. The status data is UBC's; the API, its pa
  name: UBC IT Service Status API
  slug: it-status
- baseURL: https://oc-index.library.ubc.ca
  baseurl_source: declared
  description: Collection-level metadata and item traversal.
  name: University of British Columbia Collections API
  phrasing_intents:
  - id: listCollections
    intent: List all Open Collections collections
    question: Which collections are indexed in Open Collections?
  - id: getCollection
    intent: Get metadata for one collection
    question: What is the description and metadata of a single Open Collections collection?
  - id: listCollectionItems
    intent: List the items in a collection
    question: What items are in a particular Open Collections collection?
  - id: getCollectionItem
    intent: Get metadata for one item
    question: What metadata is stored for a single digitized item?
  phrasing_ops: 4
  slug: ubc-collections-api
artifact_total: 49
collections:
- collection_type: open
  name: UBC Abacus Dataverse Access API
  slug: open-ubc-access-api
- collection_type: open
  name: UBC Abacus Dataverse Access Admin API
  slug: open-ubc-admin-api
- collection_type: open
  name: UBC Abacus Dataverse Access Batch API
  slug: open-ubc-batch-api
- collection_type: open
  name: UBC Abacus Dataverse Access Builtin Users API
  slug: open-ubc-builtin-users-api
- collection_type: open
  name: UBC Abacus Dataverse Access Datasets API
  slug: open-ubc-datasets-api
- collection_type: open
  name: UBC Abacus Dataverse Access Datatags API
  slug: open-ubc-datatags-api
- collection_type: open
  name: UBC Abacus Dataverse Access Dataverses API
  slug: open-ubc-dataverses-api
- collection_type: open
  name: UBC Abacus Dataverse Access Edit API
  slug: open-ubc-edit-api
- collection_type: open
  name: UBC Abacus Dataverse Access Files API
  slug: open-ubc-files-api
- collection_type: open
  name: UBC Abacus Dataverse Access Harvest API
  slug: open-ubc-harvest-api
- collection_type: open
  name: UBC Abacus Dataverse Access Info API
  slug: open-ubc-info-api
- collection_type: open
  name: UBC Abacus Dataverse Access Ingest API
  slug: open-ubc-ingest-api
- collection_type: open
  name: UBC Abacus Dataverse Access Mail API
  slug: open-ubc-mail-api
- collection_type: open
  name: UBC Abacus Dataverse Access Meta API
  slug: open-ubc-meta-api
- collection_type: open
  name: UBC Abacus Dataverse Access Metadatablocks API
  slug: open-ubc-metadatablocks-api
- collection_type: open
  name: UBC Abacus Dataverse Access Mydata API
  slug: open-ubc-mydata-api
- collection_type: open
  name: UBC Abacus Dataverse Access Notifications API
  slug: open-ubc-notifications-api
- collection_type: open
  name: UBC Abacus Dataverse Access Pids API
  slug: open-ubc-pids-api
- collection_type: open
  name: UBC Abacus Dataverse Access Roles API
  slug: open-ubc-roles-api
- collection_type: open
  name: UBC Abacus Dataverse Access Search API
  slug: open-ubc-search-api
- collection_type: open
  name: UBC Abacus Dataverse Access Users API
  slug: open-ubc-users-api
- collection_type: open
  name: UBC Abacus Dataverse Access Workflows API
  slug: open-ubc-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/ubc/capabilities/ubc-capability-edges.yml
  title: University of British Columbia Business Capability Map
  type: CapabilityMap
  url: capabilities/ubc-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ubc.ca/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.library.ubc.ca/docs
- group: docs
  title: ''
  type: Documentation
  url: https://open.library.ubc.ca/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/ubc-library/docs-open-collections-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ubc-library
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/ubc/
- group: company
  title: ''
  type: Blog
  url: https://news.ubc.ca/feed/
- group: operate
  title: ''
  type: Status
  url: https://status.it.ubc.ca
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ubc.ca/site/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacymatters.ubc.ca/
- group: operate
  title: ''
  type: Support
  url: https://cio.ubc.ca/data-governance/data-governance-services/access-ubc-data
- group: other
  title: ''
  type: OpenData
  url: https://abacus.library.ubc.ca/dataverse/ubc_open
- group: other
  title: ''
  type: ResearchRepository
  url: https://abacus.library.ubc.ca/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.library.ubc.ca/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://calendar.ubc.ca/
- group: other
  title: ''
  type: IdentityFederation
  url: https://authentication.ubc.ca/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://arc.ubc.ca/
- group: other
  title: ''
  type: AIPolicy
  url: https://genai.ubc.ca/guidance/principles/
- group: build
  title: ''
  type: AITooling
  url: https://genai.ubc.ca/
- group: design
  href: https://artifacts.apis.io/ubc/conformance/ubc-domain-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubc-domain-standards-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ubc/authentication/ubc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ubc/scopes/ubc-scopes.yml
  title: ''
  type: Scopes
  url: scopes/ubc-scopes.yml
- group: design
  href: https://artifacts.apis.io/ubc/errors/ubc-errors.yml
  title: ''
  type: Errors
  url: errors/ubc-errors.yml
- group: design
  href: https://artifacts.apis.io/ubc/lifecycle/ubc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ubc-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ubc/agentic-access/ubc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ubc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ubc/security/ubc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ubc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ubc/security/ubc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ubc/plans/ubc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ubc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ubc/rate-limits/ubc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ubc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ubc/finops/ubc-finops.yml
  title: ''
  type: FinOps
  url: finops/ubc-finops.yml
- group: other
  href: https://artifacts.apis.io/ubc/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/ubc/terms/ubc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ubc-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/ubc/ai-preferences/ubc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ubc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ubc/data-license/ubc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ubc-data-license.yml
created: '2026-06-03'
description: 'The University of British Columbia is a public research university with campuses in Vancouver and Kelowna, British Columbia, and a member of Canada''s U15 research group. Its programmable footprint is real but narrow, and almost all of it sits in UBC Library rather than in central IT. UBC Library operates the Open Collections API over the university''s digitized archival and research collections, a IIIF Presentation endpoint over the same items, and the Abacus research-data repository — a Dataverse 5.9 deployment on UBC''s own infrastructure that also serves a live OAI-PMH archive emitting DataCite kernel-4 and DDI Codebook metadata. Central IT publishes exactly one machine-readable artifact to the open internet: the SAML metadata for UBC''s own Shibboleth identity provider at authentication.ubc.ca. Everything else the Office of the CIO runs is deliberately closed — the Integration Enablement Centre''s MuleSoft gateway answers at api.ubc.ca with a flat 403, its API catalogue
  sits behind UBC''s Confluence login, and entitlement is granted per-API through a Data Access Framework request rather than a developer portal. There is no public course, timetable or registrar API; course planning moved into Workday and the community projects that fill the gap are student-built and not endorsed by the university. UBC has no central developer portal, no API changelog and no deprecation policy, and every ubc.ca host sits behind a bot defence that answers automated clients with an HTML block page carrying HTTP 200.'
examples:
- key_count: 4
  name: University of British Columbia Get Dataverse Example
  slug: ubc-get-dataverse-example
- key_count: 2
  name: University of British Columbia Open Collections Collection Example
  slug: ubc-open-collections-collection-example
- key_count: 2
  name: University of British Columbia Open Collections Items Example
  slug: ubc-open-collections-items-example
- key_count: 2
  name: University of British Columbia Open Collections Search Example
  slug: ubc-open-collections-search-example
- key_count: 4
  name: University of British Columbia Search Datasets Example
  slug: ubc-search-datasets-example
finops:
- has_sources: true
  method: generated
  name: University of British Columbia Finops
  primary_unit: ''
  service_category: Education
  slug: ubc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ubc.png
json_schemas:
- name: UBC Abacus Dataverse DataFile
  property_count: 14
  slug: ubc-datafile
- name: UBC Abacus Dataverse Dataset
  property_count: 16
  slug: ubc-dataset
- name: UBC Abacus Dataverse Collection
  property_count: 11
  slug: ubc-dataverse
json_structures:
- name: University of British Columbia Dataset Structure
  property_count: 13
  slug: ubc-dataset-structure
- name: University of British Columbia Dataverse Structure
  property_count: 8
  slug: ubc-dataverse-structure
jsonld:
- class_count: 15
  name: Ubc Context
  property_count: 9
  slug: ubc-context
layout: provider
modified: '2026-08-19'
name: University of British Columbia
nav: Providers
network: true
overview: 'University of British Columbia publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including UBC Library Abacus Dataverse API, Collections API, and 5 more. Tagged areas include Education, Higher Education, University, Public Research University, and Canada.


  The University of British Columbia catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of British Columbia''s developer surface includes documentation, API reference, engineering blog, status page, support, authentication, and 29 more developer resources.'
plans:
- name: University of British Columbia Plans Pricing
  plan_count: 2
  slug: ubc-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: University of British Columbia Rate Limits
  slug: ubc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of British Columbia — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ubc-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: University of British Columbia API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: ubc-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 18.4
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.26
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.3
    catalog_earned_first_party: 12.0
    catalog_gap: 47.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 17.4
    contract_quality: 59.7
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - north-america
    - united-kingdom-ireland
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ubc/ubc-2026-06-20T195923.png
security:
- kind: authentication
  name: University of British Columbia Authentication
  slug: ubc-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of British Columbia Domain Security
  slug: ubc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of British Columbia Vulnerability Disclosure
  slug: ubc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ubc
tags:
- Education
- Higher Education
- University
- Public Research University
- Canada
- British Columbia
- U15
- Library
- Digital Collections
- Research Data
- Research Repository
- Open Data
- Identity Federation
- OAI-PMH
- IIIF
- Dataverse
website: https://www.ubc.ca/
---
