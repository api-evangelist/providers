---
access_model:
  confidence: high
  label: Free and keyless - no developer portal, no API keys; gated services use SAML federation
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    operation_distinctiveness: mostly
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 379
  human_in_the_loop: 9
  name: UCLouvain Agentic Access
  operation_count: 840
  slug: uclouvain-agentic-access
  summary_line: 840 operations · 379 acting · 9 human-in-the-loop
api_count: 3
apis:
- description: 'Open Data @ UCLouvain is the institution''s research-data repository, running Dataverse 6.8 on UCLouvain infrastructure at dataverse.uclouvain.be and minting DOIs under UCLouvain''s own Crossref prefix '
  name: Open Data @ UCLouvain -- Dataverse deployment (Native + Search API)
  slug: dataverse-native-api
- description: OAI-PMH 2.0 metadata-harvesting endpoint for the UCLouvain research-data repository. Identify returns repositoryName "Open Data @ UCLouvain Dataverse OAI Archive", adminEmail cism-support@uclouvain.be
  name: Open Data @ UCLouvain Dataverse OAI-PMH
  slug: dataverse-oai
- description: DIAL.pr, branded BOREAL, is UCLouvain's institutional repository for the research publications of its professors and staff. It runs DSpace-CRIS 8.1 (cris-2025.01.00) on the UCLouvain host research.dia
  name: DIAL.pr (BOREAL) -- DSpace-CRIS REST API
  slug: dial-pr-rest
- description: 'OAI-PMH 2.0 harvesting endpoint for DIAL.pr, UCLouvain''s research-publications repository. Identify returns repositoryName "Dial.pr", adminEmail bibsys@uclouvain.be, earliestDatestamp 2026-04-07 (the '
  name: DIAL.pr OAI-PMH
  slug: dial-pr-oai
- description: DIAL.mem is UCLouvain's institutional repository for master's theses, part of the DIAL (Digital Access to Libraries) family. It runs the same DSpace-CRIS 8.1 stack as DIAL.pr, on the UCLouvain host th
  name: DIAL.mem -- DSpace-CRIS REST API
  slug: dial-mem-rest
- description: OAI-PMH 2.0 harvesting endpoint for DIAL.mem, UCLouvain's master's-thesis repository. Identify returns repositoryName "Dial.mem", adminEmail bibsys@uclouvain.be, earliestDatestamp 2025-05-14. Institut
  name: DIAL.mem OAI-PMH
  slug: dial-mem-oai
- description: OER-UCLouvain is the institution's open educational resources repository, running DSpace JSPUI on oer.uclouvain.be (CNAME dspace.sipr.ucl.ac.be, UCLouvain's own SIPR infrastructure). Its OAI-PMH 2.0 e
  name: OER-UCLouvain OAI-PMH
  slug: oer-oai
- description: UCLouvain runs its own Shibboleth identity provider and publishes signed SAML 2.0 entity metadata at a stable, unauthenticated URL. entityID https://idp.uclouvain.be/idp/shibboleth, shibmd:Scope uclou
  name: UCLouvain Shibboleth Identity Provider -- SAML 2.0 metadata
  slug: identity-federation
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Instances API from UCLouvain — 51 operation(s) for instances.
  name: UCLouvain Instances API
  slug: uclouvain-instances-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 0
  description: The Jobs API from UCLouvain — 7 operation(s) for jobs.
  name: UCLouvain Jobs API
  slug: uclouvain-jobs-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  description: The Logs API from UCLouvain — 8 operation(s) for logs.
  name: UCLouvain Logs API
  slug: uclouvain-logs-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 0
  description: The Networking API from UCLouvain — 37 operation(s) for networking.
  name: UCLouvain Networking API
  slug: uclouvain-networking-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 0
  description: The Other API from UCLouvain — 6 operation(s) for other.
  name: UCLouvain Other API
  slug: uclouvain-other-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Patients API from UCLouvain — 32 operation(s) for patients.
  name: UCLouvain Patients API
  slug: uclouvain-patients-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Series API from UCLouvain — 33 operation(s) for series.
  name: UCLouvain Series API
  slug: uclouvain-series-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Studies API from UCLouvain — 34 operation(s) for studies.
  name: UCLouvain Studies API
  slug: uclouvain-studies-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The System API from UCLouvain — 33 operation(s) for system.
  name: UCLouvain System API
  slug: uclouvain-system-api
- baseURL: https://orthanc.uclouvain.be/demo/
  baseurl_source: declared
  conformant_ops: 1
  description: The Tracking changes API from UCLouvain — 2 operation(s) for tracking changes.
  name: UCLouvain Tracking changes API
  slug: uclouvain-tracking-changes-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Access API from UCLouvain, for access.
  name: UCLouvain Access API
  slug: uclouvain-access-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: Uploads a set of files to a dataset
  name: UCLouvain Add Files To Dataset API
  slug: uclouvain-addfilestodataset-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: Uploads a file for a dataset
  name: UCLouvain Add File To Dataset API
  slug: uclouvain-addfiletodataset-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: Uploads a Globus file for a dataset
  name: UCLouvain Add Globus Files To Dataset API
  slug: uclouvain-addglobusfilestodataset-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Admin API from UCLouvain, for admin.
  name: UCLouvain Admin API
  slug: uclouvain-admin-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Batch API from UCLouvain, for batch.
  name: UCLouvain Batch API
  slug: uclouvain-batch-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Builtin Users API from UCLouvain, for builtin users.
  name: UCLouvain Builtin Users API
  slug: uclouvain-builtin-users-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Datasetfields API from UCLouvain, for datasetfields.
  name: UCLouvain Datasetfields API
  slug: uclouvain-datasetfields-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Datasets API from UCLouvain, for datasets.
  name: UCLouvain Datasets API
  slug: uclouvain-datasets-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Datatags API from UCLouvain, for datatags.
  name: UCLouvain Datatags API
  slug: uclouvain-datatags-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The DataverseFeaturedItems API from UCLouvain, for dataversefeatureditems.
  name: UCLouvain Dataverse Featured Items API
  slug: uclouvain-dataversefeatureditems-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Dataverses API from UCLouvain, for dataverses.
  name: UCLouvain Dataverses API
  slug: uclouvain-dataverses-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Edit API from UCLouvain, for edit.
  name: UCLouvain Edit API
  slug: uclouvain-edit-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Files API from UCLouvain, for files.
  name: UCLouvain Files API
  slug: uclouvain-files-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Harvest API from UCLouvain, for harvest.
  name: UCLouvain Harvest API
  slug: uclouvain-harvest-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Inbox API from UCLouvain, for inbox.
  name: UCLouvain Inbox API
  slug: uclouvain-inbox-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Info API from UCLouvain, for info.
  name: UCLouvain Info API
  slug: uclouvain-info-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Ingest API from UCLouvain, for ingest.
  name: UCLouvain Ingest API
  slug: uclouvain-ingest-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Licenses API from UCLouvain, for licenses.
  name: UCLouvain Licenses API
  slug: uclouvain-licenses-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Localcontexts API from UCLouvain, for localcontexts.
  name: UCLouvain Localcontexts API
  slug: uclouvain-localcontexts-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Logout API from UCLouvain, for logout.
  name: UCLouvain Logout API
  slug: uclouvain-logout-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Mail API from UCLouvain, for mail.
  name: UCLouvain Mail API
  slug: uclouvain-mail-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Meta API from UCLouvain, for meta.
  name: UCLouvain Meta API
  slug: uclouvain-meta-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Metadatablocks API from UCLouvain, for metadatablocks.
  name: UCLouvain Metadatablocks API
  slug: uclouvain-metadatablocks-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Mydata API from UCLouvain, for mydata.
  name: UCLouvain Mydata API
  slug: uclouvain-mydata-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Notifications API from UCLouvain, for notifications.
  name: UCLouvain Notifications API
  slug: uclouvain-notifications-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Pids API from UCLouvain, for pids.
  name: UCLouvain Pids API
  slug: uclouvain-pids-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: Replace a file to a dataset
  name: UCLouvain Replace Files In Dataset API
  slug: uclouvain-replacefilesindataset-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Roles API from UCLouvain, for roles.
  name: UCLouvain Roles API
  slug: uclouvain-roles-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: Save Auxiliary File With Version
  name: UCLouvain Save Auxiliary File With Version API
  slug: uclouvain-saveauxiliaryfilewithversion-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Search API from UCLouvain, for search.
  name: UCLouvain Search API
  slug: uclouvain-search-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: Uploads a logo for a dataset
  name: UCLouvain Upload Dataset Logo API
  slug: uclouvain-uploaddatasetlogo-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Users API from UCLouvain, for users.
  name: UCLouvain Users API
  slug: uclouvain-users-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Workflows API from UCLouvain, for workflows.
  name: UCLouvain Workflows API
  slug: uclouvain-workflows-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The External Tools API from UCLouvain, for external tools.
  name: UCLouvain External Tools API
  slug: uclouvain-external-tools-api
- baseURL: https://dataverse.uclouvain.be/api
  baseurl_source: declared
  description: The Send Feedback API from UCLouvain, for send feedback.
  name: UCLouvain Send Feedback API
  slug: uclouvain-send-feedback-api
artifact_total: 69
common:
- group: design
  href: https://artifacts.apis.io/uclouvain/json-ld/uclouvain-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uclouvain-context.jsonld
- group: design
  href: https://artifacts.apis.io/uclouvain/data-model/uclouvain-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uclouvain-data-model.yml
- group: design
  href: https://artifacts.apis.io/uclouvain/errors/uclouvain-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uclouvain-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/uclouvain/agentic-access/uclouvain-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uclouvain-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/uclouvain/rules/uclouvain-rules.yml
  title: ''
  type: Spectral
  url: rules/uclouvain-rules.yml
- group: design
  href: https://artifacts.apis.io/uclouvain/vocabulary/uclouvain-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uclouvain-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uclouvain/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/uclouvain/security/uclouvain-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/uclouvain-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/uclouvain/conformance/uclouvain-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uclouvain-conformance.yml
- group: auth
  href: https://artifacts.apis.io/uclouvain/well-known/uclouvain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uclouvain-security.txt
- group: agent
  href: https://artifacts.apis.io/uclouvain/well-known/uclouvain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uclouvain-well-known.yml
- group: other
  href: https://artifacts.apis.io/uclouvain/hosts/uclouvain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uclouvain-hosts.yml
- group: build
  href: https://artifacts.apis.io/uclouvain/integrations/uclouvain-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/uclouvain-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://uclouvain.be/en/support
- group: company
  title: ''
  type: Newsroom
  url: https://uclouvain.be/en/press
- group: company
  title: ''
  type: BlogRSS
  url: https://uclouvain.be/fr/rss.xml
- group: company
  title: ''
  type: Website
  url: https://uclouvain.be/en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uclouvain
- group: company
  title: ''
  type: LinkedIn
  url: https://be.linkedin.com/school/uclouvain/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uclouvain.be/en/privacy
- group: other
  title: ''
  type: OpenData
  url: https://dataverse.uclouvain.be/
- group: other
  title: ''
  type: ResearchRepository
  url: https://research.dial.uclouvain.be/home
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.uclouvain.be/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://uclouvain.be/en/cism/cism-platform
- group: learn
  title: ''
  type: CourseCatalog
  url: https://uclouvain.be/en/study-programme
- group: other
  title: ''
  type: AIPolicy
  url: https://uclouvain.be/en/ai/documents
- group: build
  title: ''
  type: AITooling
  url: https://uclouvain.be/en/ai
- group: docs
  title: ''
  type: Documentation
  url: https://orthanc.uclouvain.be/book/
- group: docs
  title: ''
  type: APIReference
  url: https://orthanc.uclouvain.be/api/index.html
- group: design
  href: https://artifacts.apis.io/uclouvain/conformance/uclouvain-education-standards.yml
  title: ''
  type: Conformance
  url: conformance/uclouvain-education-standards.yml
- group: auth
  href: https://artifacts.apis.io/uclouvain/authentication/uclouvain-identity-federation.yml
  title: ''
  type: Authentication
  url: authentication/uclouvain-identity-federation.yml
- group: auth
  href: https://artifacts.apis.io/uclouvain/security/uclouvain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uclouvain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uclouvain/security/uclouvain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uclouvain-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/uclouvain/plans/uclouvain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uclouvain-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uclouvain/rate-limits/uclouvain-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uclouvain-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uclouvain/finops/uclouvain-finops.yml
  title: ''
  type: FinOps
  url: finops/uclouvain-finops.yml
- group: other
  href: https://artifacts.apis.io/uclouvain/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/uclouvain/privacy/uclouvain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uclouvain-privacy-policy.yml
created: '2026-06-03'
description: 'UCLouvain (Universite catholique de Louvain) is Belgium''s largest French-speaking university -- a private institution subsidised by public authorities, Catholic in identity, based in Louvain-la-Neuve with campuses in Brussels, Mons, Tournai, Charleroi and Namur, and ranked #203 in the QS World University Rankings 2025. Its programmable footprint is small, real, and mostly NOT its own engineering. UCLouvain operates no public developer portal, issues no API keys, and api.uclouvain.be answers 503 with no backend behind it. What it does operate, verified live on 2026-08-30: the Orthanc medical-imaging ecosystem -- a genuinely UCLouvain-authored open-source project run out of ICTEAM''s Health Informatics Lab, publishing a 239-path OpenAPI 3.0 contract and a public demo server; four OAI-PMH 2.0 repositories (Dataverse open data, DIAL.pr research publications, DIAL.mem master''s theses, OER-UCLouvain open educational resources); a SAML 2.0 / Shibboleth identity provider registered
  with the Belnet federation and exported to eduGAIN; and Crossref membership in its own right, minting DOIs under prefix 10.14428. Everything else that looks like a UCLouvain API is a product''s contract running on a UCLouvain host: the Dataverse 6.8 Native API and the DSpace-CRIS 8.1 REST API behind DIAL are recorded here as tenant deployments, not as UCLouvain''s contracts. An earlier profile of this repository credited UCLouvain with 36 OpenAPI definitions that were in fact one Dataverse product spec split by tag -- a contract eight institutions in this catalog ship identically. Those have been removed.'
examples:
- key_count: 7
  name: UCLouvain Orthanc System Example
  slug: uclouvain-orthanc-system-example
finops:
- has_sources: true
  method: derived
  name: UCLouvain Finops
  primary_unit: ''
  service_category: Education
  slug: uclouvain-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uclouvain.png
json_schemas:
- name: BundleDownloadInstance
  property_count: 5
  slug: uclouvain-bundle-download-instance
- name: DownloadInstance
  property_count: 10
  slug: uclouvain-download-instance
jsonld:
- class_count: 120
  name: Uclouvain Context
  property_count: 815
  slug: uclouvain-context
layout: provider
modified: '2026-10-06'
name: UCLouvain
nav: Providers
network: true
overview: 'UCLouvain publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Instances API, Jobs API, Logs API, and 51 more. Tagged areas include University, Higher Education, Education, Belgium, and Private Research University.


  The UCLouvain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UCLouvain''s developer surface includes support, documentation, API reference, authentication, and 34 more developer resources.'
plans:
- name: UCLouvain Plans Pricing
  plan_count: 2
  slug: uclouvain-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: UCLouvain Rate Limits
  slug: uclouvain-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: UCLouvain API Rules
  rule_count: 39
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 8
  slug: uclouvain-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 18.4
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.28
  coverage:
    artifact_dirs: 31
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 38.8
    discoverability: 83.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 21.7
      derived: 0
      marker_coverage: 21.7
      total: 46
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uclouvain/uclouvain-2026-06-20T195945.png
security:
- kind: domain-security
  name: UCLouvain Domain Security
  slug: uclouvain-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UCLouvain Vulnerability Disclosure
  slug: uclouvain-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: uclouvain-list-and-view-series
  slug: uclouvain-list-and-view-series
  url: https://artifacts.apis.io/uclouvain/skills/uclouvain-list-and-view-series.md
- name: uclouvain-patient-list-and-view
  slug: uclouvain-patient-list-and-view
  url: https://artifacts.apis.io/uclouvain/skills/uclouvain-patient-list-and-view.md
- name: uclouvain-studies-list-and-view
  slug: uclouvain-studies-list-and-view
  url: https://artifacts.apis.io/uclouvain/skills/uclouvain-studies-list-and-view.md
- name: uclouvain-upload-and-list-instances
  slug: uclouvain-upload-and-list-instances
  url: https://artifacts.apis.io/uclouvain/skills/uclouvain-upload-and-list-instances.md
slug: uclouvain
tags:
- University
- Higher Education
- Education
- Belgium
- Private Research University
- Open Data
- Research Data
- Open Science
- Institutional Repository
- OAI-PMH
- Identity Federation
- Open Source
- Medical Imaging
- Library
website: https://uclouvain.be/en
---
