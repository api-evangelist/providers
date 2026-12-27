---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 185
  human_in_the_loop: 4
  name: Emory University Agentic Access
  operation_count: 344
  slug: emory-agentic-access
  summary_line: 344 operations · 185 acting · 4 human-in-the-loop
api_count: 1
apis:
- description: Emory's instance of the Instructure Canvas learning management system exposes the standard Canvas LMS REST API. Access requires an Emory Canvas account and developer keys / API access tokens; the refe
  name: Emory Canvas LMS REST API
  slug: canvas-lms
- description: 'Emory operates a federated Shibboleth identity provider for SAML-based single sign-on across institutional and partner services (InCommon federation). The IdP metadata endpoint is publicly reachable; '
  name: Emory Identity (Shibboleth / SAML)
  slug: shibboleth
- description: Emory Libraries (Library Technology and Digital Strategies) maintains a large public open-source GitHub organization with ~120 repositories, including the dlp-curate preservation workbench, TheKeep ar
  name: Emory Libraries Digital Repository Software
  slug: libraries-github
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: annotation resource
  name: Emory University Annotation API
  slug: emory-annotation-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: api_key resource
  name: Emory University API Key API
  slug: emory-api-key-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: assetstore resource
  name: Emory University Assetstore API
  slug: emory-assetstore-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: collection resource
  name: Emory University Collection API
  slug: emory-collection-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: dicomweb_assetstore resource
  name: Emory University Dicomweb Assetstore API
  slug: emory-dicomweb-assetstore-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: file resource
  name: Emory University File API
  slug: emory-file-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: files resource
  name: Emory University Files API
  slug: emory-files-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: folder resource
  name: Emory University Folder API
  slug: emory-folder-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: group resource
  name: Emory University Group API
  slug: emory-group-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: histomicsui resource
  name: Emory University Histomicsui API
  slug: emory-histomicsui-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: homepage resource
  name: Emory University Homepage API
  slug: emory-homepage-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: item resource
  name: Emory University Item API
  slug: emory-item-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: job resource
  name: Emory University Job API
  slug: emory-job-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: large_image resource
  name: Emory University Large Image API
  slug: emory-large-image-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: notification resource
  name: Emory University Notification API
  slug: emory-notification-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: resource resource
  name: Emory University Resource API
  slug: emory-resource-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: slicer_cli_web resource
  name: Emory University Slicer Cli Web API
  slug: emory-slicer-cli-web-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: system resource
  name: Emory University System API
  slug: emory-system-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: tcga resource
  name: Emory University Tcga API
  slug: emory-tcga-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: token resource
  name: Emory University Token API
  slug: emory-token-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: user resource
  name: Emory University User API
  slug: emory-user-api
- baseURL: https://computablebrain.emory.edu/api/v1
  baseurl_source: declared
  description: worker resource
  name: Emory University Worker API
  slug: emory-worker-api
- description: The Emory Libraries Digital Library Program discovery layer (dlp-lux) exposes its Blacklight search index as a JSON:API document at /catalog.json. Query, paginate and read digital collection records —
  name: Emory Digital Library Program Search API (Blacklight JSON:API)
  slug: dlp-lux-search
- description: OpenEmory is Emory's open-access institutional repository, running Samvera Hyrax 5.2.0 on Emory infrastructure. It publishes a ResourceSync source description at /.well-known/resourcesync and a capabi
  name: OpenEmory Repository (Samvera Hyrax / ResourceSync)
  slug: openemory-resourcesync
- description: Emory's Shibboleth identity provider is registered in the InCommon federation and is therefore resolvable through the InCommon Metadata Query service and, by InCommon's eduGAIN interfederation, intern
  name: Emory in the InCommon Identity Federation
  slug: incommon-federation
- description: Emory University is registered in ROR, the open registry of research organization identifiers, under ROR ID 03czfpz43. The registry is shared because every research organization is in it — that is a f
  name: Emory University in the Research Organization Registry (ROR)
  slug: ror-registration
- description: 'Library discovery and catalog search for Emory Libraries runs on Ex Libris Primo VE. The Emory entry point search.library.emory.edu redirects to the vendor''s hosted view. The collections and holdings '
  name: Emory Libraries Discovery (Ex Libris Primo VE)
  slug: primo-discovery
- description: Course Atlas is Emory's published course catalog and class schedule. It is a CourseLeaf (Leepfrog Technologies) tenancy on an Emory hostname. The catalog content is Emory's; the application and any AP
  name: Emory Course Atlas (CourseLeaf)
  provenance: unpublished
  slug: course-atlas
artifact_total: 74
collections:
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation API
  slug: open-emory-annotation-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation api_key API
  slug: open-emory-api-key-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation assetstore API
  slug: open-emory-assetstore-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation collection API
  slug: open-emory-collection-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation dicomweb_assetstore API
  slug: open-emory-dicomweb-assetstore-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation file API
  slug: open-emory-file-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation files API
  slug: open-emory-files-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation folder API
  slug: open-emory-folder-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation group API
  slug: open-emory-group-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation histomicsui API
  slug: open-emory-histomicsui-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation homepage API
  slug: open-emory-homepage-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation item API
  slug: open-emory-item-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation job API
  slug: open-emory-job-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation large_image API
  slug: open-emory-large-image-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation notification API
  slug: open-emory-notification-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation resource API
  slug: open-emory-resource-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation slicer_cli_web API
  slug: open-emory-slicer-cli-web-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation system API
  slug: open-emory-system-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation tcga API
  slug: open-emory-tcga-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation token API
  slug: open-emory-token-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation user API
  slug: open-emory-user-api
- collection_type: open
  name: Girder REST API (Emory Digital Slide Archive) annotation worker API
  slug: open-emory-worker-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/emory-libraries/dlp-curate/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/emory-libraries/dlp-curate/releases
- group: agent
  href: https://artifacts.apis.io/emory/agentic-access/emory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/emory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/emory/security/emory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emory-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emory/authentication/emory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emory-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.emory.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://it.emory.edu/catalog/index.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/emory-libraries
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/emory-libraries/dlp-curate
- group: auth
  title: ''
  type: Authentication
  url: https://login.emory.edu/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/emory-university/
- group: commercial
  href: https://artifacts.apis.io/emory/plans/emory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emory-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/emory/rate-limits/emory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emory-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emory/finops/emory-finops.yml
  title: ''
  type: FinOps
  url: finops/emory-finops.yml
- group: other
  href: https://artifacts.apis.io/emory/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  title: ''
  type: ResearchRepository
  url: https://open.library.emory.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://search.library.emory.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://atlas.emory.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://login.emory.edu/idp/shibboleth
- group: other
  title: ''
  type: OpenData
  url: https://digital.library.emory.edu/catalog.json
- group: design
  href: https://artifacts.apis.io/emory/conformance/emory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emory-conformance.yml
- group: design
  href: https://artifacts.apis.io/emory/lifecycle/emory-digital-slide-archive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emory-digital-slide-archive-lifecycle.yml
- group: company
  title: ''
  type: Blog
  url: https://emory-libraries.github.io/
- group: operate
  title: ''
  type: Support
  url: https://it.emory.edu/support/index.html
created: '2026-06-03'
description: 'Emory University is a private research university in Atlanta, Georgia, and a member of the Association of American Universities. Its programmable footprint is small, federated across units, and — as of the 2026-09-01 re-profile — partly retired. Emory operates no central developer portal and no public course, campus or open-data API. The surfaces it genuinely runs itself are: a Shibboleth/SAML identity provider at login.emory.edu, registered in InCommon and reachable through eduGAIN, which is the strongest machine-readable thing the institution publishes; two Emory Libraries applications built on the division''s own open-source Rails code (a Blacklight JSON:API search endpoint at digital.library.emory.edu and a Samvera Hyrax repository at open.library.emory.edu that exposes a ResourceSync capability list); and a large public GitHub organization, emory-libraries, holding the Hyrax/Samvera software those systems run on. The Girder-based Digital Slide Archive REST API at computablebrain.emory.edu
  was Emory-operated and is the source of the 22 OpenAPI contracts held here, but the host now serves a stock nginx page and refuses TLS; those contracts are kept as a retired, correctly attributed Emory surface. Everything else that looks like an Emory API is a tenancy: Canvas on Instructure, library discovery on Ex Libris Primo, and the Course Atlas catalog on CourseLeaf.'
examples:
- key_count: 2
  name: Emory University Get Item Example
  slug: emory-get-item-example
- key_count: 2
  name: Emory University List Annotations Example
  slug: emory-list-annotations-example
- key_count: 2
  name: Emory University List Collections Example
  slug: emory-list-collections-example
- key_count: 2
  name: Emory University List Folders Example
  slug: emory-list-folders-example
finops:
- has_sources: true
  method: generated
  name: Emory University Finops
  primary_unit: ''
  service_category: Education
  slug: emory-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emory.png
json_schemas:
- name: Girder Annotation
  property_count: 14
  slug: emory-annotation
- name: Girder Collection
  property_count: 10
  slug: emory-collection
- name: Girder Folder
  property_count: 15
  slug: emory-folder
- name: Girder Item
  property_count: 13
  slug: emory-item
json_structures:
- name: Emory University Annotation Structure
  property_count: 14
  slug: emory-annotation-structure
- name: Emory University Collection Structure
  property_count: 10
  slug: emory-collection-structure
- name: Emory University Folder Structure
  property_count: 15
  slug: emory-folder-structure
- name: Emory University Item Structure
  property_count: 13
  slug: emory-item-structure
jsonld:
- class_count: 13
  name: Emory Context
  property_count: 9
  slug: emory-context
layout: provider
modified: '2026-09-01'
name: Emory University
nav: Providers
network: true
overview: 'Emory University publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Annotation API, API Key API, and Assetstore API. Tagged areas include University, Higher Education, Education, Private Research University, and Association of American Universities.


  The Emory University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Emory University''s developer surface includes authentication, GitHub presence, engineering blog, support, and 20 more developer resources.'
plans:
- name: Emory University Plans Pricing
  plan_count: 2
  slug: emory-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Emory University Rate Limits
  slug: emory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Emory University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: emory-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 6
  extends: []
  name: Emory University API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: emory-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 32.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.6
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.7
    catalog_earned_first_party: 0.0
    catalog_gap: 62.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 58.4
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/emory/emory-2026-07-25T213244.png
security:
- kind: authentication
  name: Emory University Authentication
  slug: emory-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Emory University Domain Security
  slug: emory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emory
tags:
- University
- Higher Education
- Education
- Private Research University
- Association of American Universities
- United States
- Georgia
- Atlanta
- Research
- Library
- Research Repository
- Library Catalog
- Course Catalog
- Identity Federation
- Digital Pathology
website: https://www.emory.edu/
---
