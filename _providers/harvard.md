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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 276
  human_in_the_loop: 7
  name: Harvard University Agentic Access
  operation_count: 578
  slug: harvard-agentic-access
  summary_line: 578 operations · 276 acting · 7 human-in-the-loop
api_count: 4
apis:
- description: OAI-PMH 2.0 metadata harvesting endpoint for Harvard Dataverse. Identify returns repositoryName "Harvard Dataverse Dataverse OAI Archive" with adminEmail support@dataverse.harvard.edu, earliest datest
  name: Harvard Dataverse OAI-PMH
  slug: dataverse-oai
- description: 'Open metadata hub aggregating Harvard bibliographic metadata (12.7M+ bib records, image records, ArchivesSpace finding aids) and returning normalized MODS or Dublin Core. The public Item API needs no '
  name: Harvard Library LibraryCloud API (Open Metadata)
  slug: librarycloud
- description: REST/JSON API to the Harvard Art Museums' collections across 25 documented resources (object, person, exhibition, publication, gallery, classification, culture, medium, period, place, image, iiif, spe
  name: Harvard Art Museums API
  slug: art-museums
- description: Harvard's SAML 2.0 identity provider, entityID https://fed.huit.harvard.edu/idp/shibboleth, registered in the InCommon federation and reachable as signed machine-readable metadata through the InCommon
  name: Harvard University Shibboleth Identity Provider (InCommon)
  slug: identity-federation
- description: Harvard Law School Library Innovation Lab's digitization of US case law, served as static bulk data organized by reporter. The live REST API at api.case.law was retired in 2024 and now 301-redirects t
  name: Caselaw Access Project bulk data (Harvard Library Innovation Lab)
  slug: caselaw-access-project
- description: Perma.cc is the Harvard Law School Library Innovation Lab's link-rot service, creating permanent citable archives of web pages, and it exposes a public REST API at api.perma.cc. Ownership is confirmed
  name: Perma.cc API (Harvard Library Innovation Lab)
  slug: perma
- description: 'Harvard University Information Technology''s central catalog of administrative APIs - Courses, Person Data Service, Library Catalog, Dining, HR Departments, Zoom, Emailer and Generative AI. The portal '
  name: Harvard API Portal (HUIT)
  slug: api-portal
- description: DASH (Digital Access to Scholarship at Harvard) is Harvard's open-access institutional repository of 58,000+ scholarly works, exposing an open OAI-PMH 2.0 endpoint and a DSpace 7 HAL REST API. TENANT,
  name: Harvard DASH institutional repository (4Science-managed DSpace)
  slug: dash
- description: HOLLIS is Harvard Library's discovery layer. hollis.harvard.edu CNAMEs to hvd.primo.exlibrisgroup.com and redirects to /discovery/search?vid=01HVD_INST:HVD2, a standard Ex Libris Primo VE tenant insta
  name: HOLLIS library discovery (Ex Libris Primo VE tenancy)
  slug: hollis
- description: 'harvard.figshare.com is a Figshare institutional tenancy - the host CNAMEs directly to figshare.com. This is precisely the surface that produced the misattribution this pipeline exists to prevent: in '
  name: Harvard Figshare tenancy
  slug: figshare
- description: canvas.harvard.edu CNAMEs to harvard-vanity.instructure.com. The Canvas REST API is live on that hostname and returns a well-formed JSON 401 to an anonymous caller, which makes it the best-behaved err
  name: Canvas LMS tenancy (Instructure)
  slug: canvas
- description: harvard.zoom.us is a Zoom institutional tenancy branded "Zoom for Harvard", and a Zoom API appears in the HUIT API Portal catalog. The account is Harvard's; the API is Zoom's. Recorded so the HUIT cat
  name: Zoom tenancy
  slug: zoom
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Access API from Harvard University — 23 operation(s) for access.
  name: Harvard University Access API
  slug: harvard-access-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Actions API from Harvard University — 4 operation(s) for actions.
  name: Harvard University Actions API
  slug: harvard-actions-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: Uploads a set of files to a dataset
  name: Harvard University Add Files To Dataset API
  slug: harvard-addfilestodataset-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: Uploads a file for a dataset
  name: Harvard University Add File To Dataset API
  slug: harvard-addfiletodataset-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: Uploads a Globus file for a dataset
  name: Harvard University Add Globus Files To Dataset API
  slug: harvard-addglobusfilestodataset-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Admin API from Harvard University — 127 operation(s) for admin.
  name: Harvard University Admin API
  slug: harvard-admin-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Batch API from Harvard University — 3 operation(s) for batch.
  name: Harvard University Batch API
  slug: harvard-batch-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Builtin Users API from Harvard University — 4 operation(s) for builtin users.
  name: Harvard University Builtin Users API
  slug: harvard-builtin-users-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Datasetfields API from Harvard University — 1 operation(s) for datasetfields.
  name: Harvard University Datasetfields API
  slug: harvard-datasetfields-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Datasets API from Harvard University — 102 operation(s) for datasets.
  name: Harvard University Datasets API
  slug: harvard-datasets-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Datatags API from Harvard University — 1 operation(s) for datatags.
  name: Harvard University Datatags API
  slug: harvard-datatags-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The DataverseFeaturedItems API from Harvard University — 1 operation(s) for dataversefeatureditems.
  name: Harvard University Dataverse Featured Items API
  slug: harvard-dataversefeatureditems-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Dataverses API from Harvard University — 46 operation(s) for dataverses.
  name: Harvard University Dataverses API
  slug: harvard-dataverses-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Edit API from Harvard University — 1 operation(s) for edit.
  name: Harvard University Edit API
  slug: harvard-edit-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Files API from Harvard University — 21 operation(s) for files.
  name: Harvard University Files API
  slug: harvard-files-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Guestbooks API from Harvard University — 4 operation(s) for guestbooks.
  name: Harvard University Guestbooks API
  slug: harvard-guestbooks-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Harvest API from Harvard University — 7 operation(s) for harvest.
  name: Harvard University Harvest API
  slug: harvard-harvest-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Inbox API from Harvard University — 1 operation(s) for inbox.
  name: Harvard University Inbox API
  slug: harvard-inbox-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Info API from Harvard University — 53 operation(s) for info.
  name: Harvard University Info API
  slug: harvard-info-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Ingest API from Harvard University — 1 operation(s) for ingest.
  name: Harvard University Ingest API
  slug: harvard-ingest-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Licenses API from Harvard University — 6 operation(s) for licenses.
  name: Harvard University Licenses API
  slug: harvard-licenses-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Localcontexts API from Harvard University — 2 operation(s) for localcontexts.
  name: Harvard University Localcontexts API
  slug: harvard-localcontexts-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Logout API from Harvard University — 1 operation(s) for logout.
  name: Harvard University Logout API
  slug: harvard-logout-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Mail API from Harvard University — 1 operation(s) for mail.
  name: Harvard University Mail API
  slug: harvard-mail-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Meta API from Harvard University — 2 operation(s) for meta.
  name: Harvard University Meta API
  slug: harvard-meta-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Metadatablocks API from Harvard University — 2 operation(s) for metadatablocks.
  name: Harvard University Metadatablocks API
  slug: harvard-metadatablocks-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Mydata API from Harvard University — 2 operation(s) for mydata.
  name: Harvard University Mydata API
  slug: harvard-mydata-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Notifications API from Harvard University — 8 operation(s) for notifications.
  name: Harvard University Notifications API
  slug: harvard-notifications-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Pids API from Harvard University — 6 operation(s) for pids.
  name: Harvard University Pids API
  slug: harvard-pids-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: Replace a file to a dataset
  name: Harvard University Replace Files In Dataset API
  slug: harvard-replacefilesindataset-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Roles API from Harvard University — 3 operation(s) for roles.
  name: Harvard University Roles API
  slug: harvard-roles-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: Save Auxiliary File With Version
  name: Harvard University Save Auxiliary File With Version API
  slug: harvard-saveauxiliaryfilewithversion-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Search API from Harvard University — 2 operation(s) for search.
  name: Harvard University Search API
  slug: harvard-search-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: Uploads a logo for a dataset
  name: Harvard University Upload Dataset Logo API
  slug: harvard-uploaddatasetlogo-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Users API from Harvard University — 10 operation(s) for users.
  name: Harvard University Users API
  slug: harvard-users-api
- baseURL: https://dataverse.harvard.edu/api
  baseurl_source: declared
  description: The Workflows API from Harvard University — 1 operation(s) for workflows.
  name: Harvard University Workflows API
  slug: harvard-workflows-api
- baseURL: https://dataverse.harvard.edu/oai
  baseurl_source: declared
  description: The External Tools API from Harvard University, for external tools.
  name: Harvard University External Tools API
  slug: harvard-external-tools-api
- baseURL: https://dataverse.harvard.edu/oai
  baseurl_source: declared
  description: The Send Feedback API from Harvard University, for send feedback.
  name: Harvard University Send Feedback API
  slug: harvard-send-feedback-api
artifact_total: 71
common:
- group: agent
  href: https://artifacts.apis.io/harvard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/harvard/agentic-access/harvard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harvard-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/harvard/rules/harvard-rules.yml
  title: ''
  type: Spectral
  url: rules/harvard-rules.yml
- group: design
  href: https://artifacts.apis.io/harvard/rules/harvard-governance-rules.yml
  title: ''
  type: Spectral
  url: rules/harvard-governance-rules.yml
- group: design
  href: https://artifacts.apis.io/harvard/data-model/harvard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harvard-data-model.yml
- group: auth
  href: https://artifacts.apis.io/harvard/security/harvard-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/harvard-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/harvard/errors/harvard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harvard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harvard/conformance/harvard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harvard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/harvard/well-known/harvard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harvard-well-known.yml
- group: other
  href: https://artifacts.apis.io/harvard/hosts/harvard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/harvard-hosts.yml
- group: build
  href: https://artifacts.apis.io/harvard/integrations/harvard-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/harvard-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/harvard/vendors/harvard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/harvard-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://library.harvard.edu/libraries/fung
- group: company
  title: ''
  type: Newsroom
  url: https://countway.harvard.edu/news/dr-fe-del-mundo
- group: other
  title: ''
  type: Leadership
  url: https://www.harvard.edu/programs/management/
- group: other
  href: https://artifacts.apis.io/harvard/capabilities/harvard-capability-edges.yml
  title: Harvard University Business Capability Map
  type: CapabilityMap
  url: capabilities/harvard-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.harvard.edu/
- group: company
  title: ''
  type: About
  url: https://www.harvard.edu/about/
- group: docs
  title: ''
  type: Documentation
  url: https://library.harvard.edu/services-tools/harvard-library-apis-datasets
- group: docs
  title: ''
  type: APIReference
  url: https://portal.apis.huit.harvard.edu/apis
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.apis.huit.harvard.edu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/harvard
- group: build
  title: ''
  type: GitHub
  url: https://github.com/huit
- group: build
  title: ''
  type: GitHub
  url: https://github.com/harvard-lil
- group: build
  title: ''
  type: GitHub
  url: https://github.com/harvard-lts
- group: build
  title: ''
  type: GitHub
  url: https://github.com/harvard-library
- group: build
  title: ''
  type: GitHub
  url: https://github.com/harvardartmuseums
- group: build
  title: ''
  type: GitHub
  url: https://github.com/IQSS
- group: other
  title: ''
  type: ResearchRepository
  url: https://dataverse.harvard.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://library.harvard.edu/services-tools/dash
- group: build
  title: ''
  type: LibraryCatalog
  url: https://hollis.harvard.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://courses.my.harvard.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/https%3A%2F%2Ffed.huit.harvard.edu%2Fidp%2Fshibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://rc.fas.harvard.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.harvard.edu/ai/
- group: build
  title: ''
  type: AITooling
  url: https://www.harvard.edu/ai/
- group: operate
  title: ''
  type: Support
  url: https://www.harvard.edu/contact-harvard
- group: operate
  title: ''
  type: Status
  url: https://status.huit.harvard.edu/
- group: company
  title: ''
  type: Blog
  url: https://news.harvard.edu/gazette/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Harvard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/harvard-university/
- group: auth
  title: ''
  type: SecurityDisclosure
  url: https://www.harvard.edu/security-issue/
- group: docs
  href: https://artifacts.apis.io/harvard/openapi/_original/harvard-dataverse-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/harvard-dataverse-openapi.yml
- group: docs
  href: https://artifacts.apis.io/harvard/openapi/_original/harvard-lil-legal-ed-skills-hub-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/harvard-lil-legal-ed-skills-hub-openapi.yml
- group: docs
  href: https://artifacts.apis.io/harvard/json-schema/harvard-librarycloud-item.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/harvard-librarycloud-item.schema.json
- group: docs
  href: https://artifacts.apis.io/harvard/json-schema/harvard-lil-lawskills-persona-index.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/harvard-lil-lawskills-persona-index.schema.json
- group: build
  href: https://artifacts.apis.io/harvard/examples/README.yml
  title: ''
  type: Examples
  url: examples/README.yml
- group: design
  href: https://artifacts.apis.io/harvard/rules/harvard-governance-rules.yml
  title: ''
  type: Rules
  url: rules/harvard-governance-rules.yml
- group: design
  href: https://artifacts.apis.io/harvard/vocabulary/harvard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/harvard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/harvard/json-ld/harvard-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harvard-context.jsonld
- group: auth
  href: https://artifacts.apis.io/harvard/authentication/harvard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harvard-authentication.yml
- group: design
  href: https://artifacts.apis.io/harvard/errors/harvard-errors.yml
  title: ''
  type: Errors
  url: errors/harvard-errors.yml
- group: design
  href: https://artifacts.apis.io/harvard/conformance/harvard-education-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/harvard-education-domain-standards.yml
- group: design
  href: https://artifacts.apis.io/harvard/lifecycle/harvard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harvard-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/harvard/security/harvard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harvard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/harvard/security/harvard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harvard-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/harvard/plans/harvard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harvard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/harvard/rate-limits/harvard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harvard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harvard/finops/harvard-finops.yml
  title: ''
  type: FinOps
  url: finops/harvard-finops.yml
- group: other
  href: https://artifacts.apis.io/harvard/review.yml
  title: ''
  type: Review
  url: review.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/harvard-lil/skills-syllabus-traditional
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/harvard-lil/skills-hub
coverage:
  checked: '2026-12-09'
  detail: Harvard University website provides no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://www.harvard.edu
  reason: no-developer-program
  state: none
created: '2026-06-03'
description: 'Harvard University (Cambridge, Massachusetts; founded 1636; private, Ivy League) is one of the few institutions in this cohort with a genuinely institution-operated programmable footprint rather than a borrowed one. Five surfaces are Harvard''s own: the Harvard Dataverse research data repository, which runs on Harvard''s own infrastructure and whose Dataverse software is written by Harvard''s Institute for Quantitative Social Science and serves a live 450-path OpenAPI; the Harvard Library LibraryCloud open metadata API, unauthenticated over 12M+ bibliographic records; the Harvard Art Museums collections API; a Shibboleth identity provider registered in the InCommon federation with REFEDS SIRTFI assurance; and two Harvard Law School Library Innovation Lab surfaces, the Caselaw Access Project static bulk data and a 2026 OpenAPI 3.1 agent-skills hub. Alongside them sit five vendor tenancies that are just as real and are recorded as such rather than credited to Harvard: DASH runs
  on 4Science''s managed DSpace behind a harvard.edu hostname, the HOLLIS catalog is an Ex Libris Primo VE instance, harvard.figshare.com is a Figshare tenancy, canvas.harvard.edu is an Instructure tenancy, and harvard.zoom.us is a Zoom tenancy. There is no unified developer program: the central HUIT API Portal exists but its catalog, its base URLs and its credentials all sit behind HarvardKey, and the whole harvard.edu Drupal estate answers automated clients with an Akamai 403.'
examples:
- key_count: 6
  name: Harvard University Dash Dspace Rest Root
  slug: harvard-dash-dspace-rest-root
- key_count: 1
  name: Harvard University Datacite Prefix 10.7910
  slug: harvard-datacite-prefix-10.7910
- key_count: 2
  name: Harvard University Dataverse Search Response
  slug: harvard-dataverse-search-response
- key_count: 2
  name: Harvard University Librarycloud Item Response
  slug: harvard-librarycloud-item-response
- key_count: 2
  name: Harvard University Lil Lawskills Personas
  slug: harvard-lil-lawskills-personas
finops:
- has_sources: true
  method: generated
  name: Harvard University Finops
  primary_unit: ''
  service_category: Education
  slug: harvard-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/harvard.png
json_schemas:
- name: Harvard Library LibraryCloud Item response
  property_count: 2
  slug: harvard-librarycloud-item.schema
- name: Harvard LIL Legal Ed Skills Hub persona index
  property_count: 2
  slug: harvard-lil-lawskills-persona-index.schema
jsonld:
- class_count: 33
  name: Harvard Context
  property_count: 3
  slug: harvard-context
layout: provider
modified: '2026-09-16'
name: Harvard University
nav: Providers
network: true
overview: 'Harvard University publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Access API, Actions API, Add Files To Dataset API, and 47 more. Tagged areas include University, Higher Education, Education, United States, and Ivy League.


  The Harvard University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Harvard University''s developer surface includes documentation, API reference, GitHub presence, support, status page, engineering blog, code examples, and 55 more developer resources.'
plans:
- name: Harvard University Plans Pricing
  plan_count: 2
  slug: harvard-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Harvard University Rate Limits
  slug: harvard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 10
  extends: []
  name: Harvard University — governance rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 4
  slug: harvard-governance-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Harvard University API Rules
  rule_count: 40
  severity_counts:
    error: 31
    hint: 0
    info: 2
    warn: 7
  slug: harvard-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 18.4
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.24
  coverage:
    artifact_dirs: 31
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 7.5
      derived: 0
      marker_coverage: 5.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/harvard/harvard-2026-06-20T182525.png
security:
- kind: authentication
  name: Harvard University Authentication
  slug: harvard-authentication
  summary_line: 8 schemes
- kind: domain-security
  name: Harvard University Domain Security
  slug: harvard-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Harvard University Vulnerability Disclosure
  slug: harvard-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: harvard-batch-import-workflow
  slug: harvard-batch-import-workflow
  url: https://artifacts.apis.io/harvard/skills/harvard-batch-import-workflow.md
- name: harvard-create-and-start-harvest
  slug: harvard-create-and-start-harvest
  url: https://artifacts.apis.io/harvard/skills/harvard-create-and-start-harvest.md
- name: harvard-datasets-manage-assignments
  slug: harvard-datasets-manage-assignments
  url: https://artifacts.apis.io/harvard/skills/harvard-datasets-manage-assignments.md
- name: harvard-download-datafile
  slug: harvard-download-datafile
  url: https://artifacts.apis.io/harvard/skills/harvard-download-datafile.md
slug: harvard
tags:
- University
- Higher Education
- Education
- United States
- Ivy League
- Private Research University
- Research Data
- Research Repository
- Open Metadata
- OAI-PMH
- Identity Federation
- Library
- Museums
- Course Catalog
- Research Computing
website: https://www.harvard.edu/
---
