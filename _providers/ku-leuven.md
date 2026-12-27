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
  band: agent-ready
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
    dry_run_mode: true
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 255
  human_in_the_loop: 7
  name: KU Leuven Agentic Access
  operation_count: 560
  slug: ku-leuven-agentic-access
  summary_line: 560 operations · 255 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: ICTS Data Services REST API exposing public personnel / who-is-who person information. An expanded intranet variant requires a service account.
  name: KU Leuven Person Information API
  slug: person
- description: ICTS Data Services REST API exposing public educational offering data, including programs (opleidingen) and course components.
  name: KU Leuven Educational Offering (Onderwijsaanbod) API
  slug: program
- description: ICTS Data Services REST API exposing public organizational-structure information matching the institutional organizational chart. An expanded intranet variant is available via service account.
  name: KU Leuven Organizational Chart (Organigram) API
  slug: organigram
- description: ICTS Data Services REST API exposing public job vacancy / job posting data.
  name: KU Leuven Vacancies (Vacatures) API
  slug: vacancies
- description: ICTS Data Services API exposing an individual's personal timetable. Protected by OAuth 2.0 (authorization code grant) with SAML as a fallback; OAuth client credentials are issued by KU Leuven on reque
  name: KU Leuven Individual Timetable (Uurrooster) API
  slug: timetable
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Access API from KU Leuven — 23 operation(s) for access.
  name: KU Leuven Access API
  slug: ku-leuven-access-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: Uploads a set of files to a dataset
  name: KU Leuven Add Files To Dataset API
  slug: ku-leuven-addfilestodataset-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: Uploads a file for a dataset
  name: KU Leuven Add File To Dataset API
  slug: ku-leuven-addfiletodataset-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: Uploads a Globus file for a dataset
  name: KU Leuven Add Globus Files To Dataset API
  slug: ku-leuven-addglobusfilestodataset-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Admin API from KU Leuven — 131 operation(s) for admin.
  name: KU Leuven Admin API
  slug: ku-leuven-admin-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Batch API from KU Leuven — 3 operation(s) for batch.
  name: KU Leuven Batch API
  slug: ku-leuven-batch-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Builtin Users API from KU Leuven — 4 operation(s) for builtin users.
  name: KU Leuven Builtin Users API
  slug: ku-leuven-builtin-users-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Datasetfields API from KU Leuven — 1 operation(s) for datasetfields.
  name: KU Leuven Datasetfields API
  slug: ku-leuven-datasetfields-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Datasets API from KU Leuven — 92 operation(s) for datasets.
  name: KU Leuven Datasets API
  slug: ku-leuven-datasets-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Datatags API from KU Leuven — 1 operation(s) for datatags.
  name: KU Leuven Datatags API
  slug: ku-leuven-datatags-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The DataverseFeaturedItems API from KU Leuven — 1 operation(s) for dataversefeatureditems.
  name: KU Leuven DataverseFeaturedItems API
  slug: ku-leuven-dataversefeatureditems-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Dataverses API from KU Leuven — 39 operation(s) for dataverses.
  name: KU Leuven Dataverses API
  slug: ku-leuven-dataverses-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Edit API from KU Leuven — 1 operation(s) for edit.
  name: KU Leuven Edit API
  slug: ku-leuven-edit-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Files API from KU Leuven — 20 operation(s) for files.
  name: KU Leuven Files API
  slug: ku-leuven-files-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Harvest API from KU Leuven — 7 operation(s) for harvest.
  name: KU Leuven Harvest API
  slug: ku-leuven-harvest-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Inbox API from KU Leuven — 1 operation(s) for inbox.
  name: KU Leuven Inbox API
  slug: ku-leuven-inbox-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Info API from KU Leuven — 49 operation(s) for info.
  name: KU Leuven Info API
  slug: ku-leuven-info-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Ingest API from KU Leuven — 1 operation(s) for ingest.
  name: KU Leuven Ingest API
  slug: ku-leuven-ingest-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Licenses API from KU Leuven — 6 operation(s) for licenses.
  name: KU Leuven Licenses API
  slug: ku-leuven-licenses-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Localcontexts API from KU Leuven — 2 operation(s) for localcontexts.
  name: KU Leuven Localcontexts API
  slug: ku-leuven-localcontexts-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Logout API from KU Leuven — 1 operation(s) for logout.
  name: KU Leuven Logout API
  slug: ku-leuven-logout-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Mail API from KU Leuven — 1 operation(s) for mail.
  name: KU Leuven Mail API
  slug: ku-leuven-mail-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Meta API from KU Leuven — 2 operation(s) for meta.
  name: KU Leuven Meta API
  slug: ku-leuven-meta-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Metadatablocks API from KU Leuven — 2 operation(s) for metadatablocks.
  name: KU Leuven Metadatablocks API
  slug: ku-leuven-metadatablocks-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Mydata API from KU Leuven — 1 operation(s) for mydata.
  name: KU Leuven Mydata API
  slug: ku-leuven-mydata-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Notifications API from KU Leuven — 6 operation(s) for notifications.
  name: KU Leuven Notifications API
  slug: ku-leuven-notifications-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Pids API from KU Leuven — 6 operation(s) for pids.
  name: KU Leuven Pids API
  slug: ku-leuven-pids-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: Replace a file to a dataset
  name: KU Leuven Replace Files In Dataset API
  slug: ku-leuven-replacefilesindataset-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Roles API from KU Leuven — 3 operation(s) for roles.
  name: KU Leuven Roles API
  slug: ku-leuven-roles-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: Save Auxiliary File With Version
  name: KU Leuven Save Auxiliary File With Version API
  slug: ku-leuven-saveauxiliaryfilewithversion-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Search API from KU Leuven — 2 operation(s) for search.
  name: KU Leuven Search API
  slug: ku-leuven-search-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: Uploads a logo for a dataset
  name: KU Leuven Upload Dataset Logo API
  slug: ku-leuven-uploaddatasetlogo-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Users API from KU Leuven — 10 operation(s) for users.
  name: KU Leuven Users API
  slug: ku-leuven-users-api
- baseURL: https://rdr.kuleuven.be/api
  baseurl_source: declared
  description: The Workflows API from KU Leuven — 1 operation(s) for workflows.
  name: KU Leuven Workflows API
  slug: ku-leuven-workflows-api
- description: ICTS Data Services index of academic curriculum and CV records — discipline codes, research topics and the researcher's ORCID iD in the `orcId` field. Confirmed live 2026-08-19. This is the surface th
  name: KU Leuven Curriculum Information (Curriculuminformatie) API
  slug: curriculum
- description: ICTS Data Services index over the KU Leuven research database, the richest surface in the estate. Beyond free search it publishes three stored search templates — projectsbyou (by organigram unit code)
  name: KU Leuven Research Projects (Onderzoeksprojecten) API
  slug: research-projects
- description: ICTS Data Services index of research groups, 740 records live on 2026-08-19, joined to projects and to the organisational chart by unit code. Supports _search and _doc/{id} retrieval with _source fiel
  name: KU Leuven Research Teams (Onderzoeksteams) API
  slug: research-teams
- description: ICTS Data Services index of core facilities and shared research equipment, 379 records live on 2026-08-19. A machine-readable research-facility catalogue is an uncommon institutional surface and one o
  name: KU Leuven Research Infrastructure (Onderzoeksinfrastructuur) API
  slug: research-infrastructure
- description: OAI-PMH 2.0 interface of the Research Data Repository, served from KU Leuven's own host. Identify returned repositoryName "KU Leuven RDR Dataverse OAI Archive", adminEmail rdm@kuleuven.be, earliestDat
  name: KU Leuven RDR OAI-PMH Harvesting Interface
  slug: rdr-oai-pmh
- description: 'Lirias is the institutional publication repository of the KU Leuven Association, running on KU Leuven''s own host and address space. Its OAI-PMH 2.0 Identify response returned repositoryName "Lirias - '
  name: Lirias OAI-PMH Harvesting Interface
  slug: lirias-oai-pmh
- description: KU Leuven serves its own SAML 2.0 federation metadata from idp.kuleuven.be, which resolves to 134.58.64.219 inside the university's own address space — institution-operated, not a hosted IdP tenant. e
  name: KU Leuven Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: identity-federation
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 2
  description: Academic curriculum and CV information, including ORCID identifiers.
  name: KU Leuven Curriculum API
  slug: ku-leuven-curriculum-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 2
  description: Institutional organisational chart units.
  name: KU Leuven Organigram API
  slug: ku-leuven-organigram-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 3
  description: Public staff / who-is-who person information (wie-is-wie).
  name: KU Leuven Person API
  slug: ku-leuven-person-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 1
  description: Educational offering — degree programmes in the programme guide (onderwijsaanbod).
  name: KU Leuven Programs API
  slug: ku-leuven-programs-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 2
  description: Research infrastructure and core facilities from the research database.
  name: KU Leuven Research Infrastructure API
  slug: ku-leuven-researchinfrastructure-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 2
  description: Research projects from the KU Leuven research database (onderzoeksdatabank).
  name: KU Leuven Research Projects API
  slug: ku-leuven-researchprojects-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 2
  description: Research teams / groups from the research database.
  name: KU Leuven Research Teams API
  slug: ku-leuven-researchteams-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 2
  description: Public job vacancies published on the KU Leuven job site.
  name: KU Leuven Vacancies API
  slug: ku-leuven-vacancies-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  conformant_ops: 0
  description: The External Tools API from KU Leuven — 2 operation(s) for external tools.
  name: KU Leuven External Tools API
  slug: ku-leuven-external-tools-api
- baseURL: https://dataservice.kuleuven.be/employee
  baseurl_source: declared
  description: The Send Feedback API from KU Leuven — 1 operation(s) for send feedback.
  name: KU Leuven Send Feedback API
  slug: ku-leuven-send-feedback-api
artifact_total: 115
collections:
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access API
  slug: open-ku-leuven-access-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access addFilesToDataset API
  slug: open-ku-leuven-addfilestodataset-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access addFileToDataset API
  slug: open-ku-leuven-addfiletodataset-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access addGlobusFilesToDataset API
  slug: open-ku-leuven-addglobusfilestodataset-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Admin API
  slug: open-ku-leuven-admin-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Batch API
  slug: open-ku-leuven-batch-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Builtin Users API
  slug: open-ku-leuven-builtin-users-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Datasetfields API
  slug: open-ku-leuven-datasetfields-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Datasets API
  slug: open-ku-leuven-datasets-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Datatags API
  slug: open-ku-leuven-datatags-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access DataverseFeaturedItems API
  slug: open-ku-leuven-dataversefeatureditems-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Dataverses API
  slug: open-ku-leuven-dataverses-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Edit API
  slug: open-ku-leuven-edit-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access ExternalTools API
  slug: open-ku-leuven-externaltools-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Files API
  slug: open-ku-leuven-files-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Harvest API
  slug: open-ku-leuven-harvest-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Inbox API
  slug: open-ku-leuven-inbox-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Info API
  slug: open-ku-leuven-info-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Ingest API
  slug: open-ku-leuven-ingest-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Licenses API
  slug: open-ku-leuven-licenses-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Localcontexts API
  slug: open-ku-leuven-localcontexts-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Logout API
  slug: open-ku-leuven-logout-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Mail API
  slug: open-ku-leuven-mail-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Meta API
  slug: open-ku-leuven-meta-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Metadatablocks API
  slug: open-ku-leuven-metadatablocks-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Mydata API
  slug: open-ku-leuven-mydata-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Notifications API
  slug: open-ku-leuven-notifications-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Pids API
  slug: open-ku-leuven-pids-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access replaceFilesInDataset API
  slug: open-ku-leuven-replacefilesindataset-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Roles API
  slug: open-ku-leuven-roles-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access saveAuxiliaryFileWithVersion API
  slug: open-ku-leuven-saveauxiliaryfilewithversion-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Search API
  slug: open-ku-leuven-search-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Sendfeedback API
  slug: open-ku-leuven-sendfeedback-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access uploadDatasetLogo API
  slug: open-ku-leuven-uploaddatasetlogo-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Users API
  slug: open-ku-leuven-users-api
- collection_type: open
  name: KU Leuven Research Data Repository (RDR) Access Workflows API
  slug: open-ku-leuven-workflows-api
common:
- group: company
  title: ''
  type: Blog
  url: https://nieuws.kuleuven.be/en/
- group: company
  title: ''
  type: BlogRSS
  url: https://nieuws.kuleuven.be/en/latest-news/RSS
- group: agent
  href: https://artifacts.apis.io/ku-leuven/agentic-access/ku-leuven-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ku-leuven-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ku-leuven/security/ku-leuven-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ku-leuven-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ku-leuven/security/ku-leuven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ku-leuven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kuleuven.be
- group: start
  title: ''
  type: DeveloperPortal
  url: https://admin.kuleuven.be/icts/services/dataservices
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kuleuven
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/ku-leuven/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/KU-Leuven-Libraries
- group: commercial
  href: https://artifacts.apis.io/ku-leuven/plans/ku-leuven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ku-leuven-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ku-leuven/rate-limits/ku-leuven-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ku-leuven-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ku-leuven/finops/ku-leuven-finops.yml
  title: ''
  type: FinOps
  url: finops/ku-leuven-finops.yml
- group: other
  href: https://artifacts.apis.io/ku-leuven/review.yml
  title: ''
  type: Review
  url: review.yml
- group: docs
  title: ''
  type: APIReference
  url: https://rdr.kuleuven.be/openapi
- group: docs
  title: ''
  type: Documentation
  url: https://www.kuleuven.be/rdm/en/rdr/api-documentation
- group: other
  title: ''
  type: OpenData
  url: https://admin.kuleuven.be/icts/services/dataservices
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.kuleuven.be/rdm/en/rdr
- group: other
  title: ''
  type: ResearchRepository
  url: https://lirias.kuleuven.be
- group: learn
  title: ''
  type: CourseCatalog
  url: https://onderwijsaanbod.kuleuven.be
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.kuleuven.be/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://admin.kuleuven.be/icts/onderzoek/hpc
- group: build
  title: ''
  type: LibraryCatalog
  url: https://bib.kuleuven.be
- group: other
  title: ''
  type: AIPolicy
  url: https://www.kuleuven.be/english/genai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://admin.kuleuven.be/icts/services/dataservices/gebruiksvoorwaarden.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kuleuven.be/privacy
- group: operate
  title: ''
  type: Support
  url: https://admin.kuleuven.be/icts/services/dataservices/data-service-vraag
- group: auth
  title: ''
  type: Security
  url: https://admin.kuleuven.be/icts/english/responsible-disclosure
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.kuleuven.be/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/ku-leuven/authentication/ku-leuven-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ku-leuven-authentication.yml
- group: design
  href: https://artifacts.apis.io/ku-leuven/conformance/ku-leuven-education-standards.yml
  title: ''
  type: Conformance
  url: conformance/ku-leuven-education-standards.yml
- group: design
  href: https://artifacts.apis.io/ku-leuven/errors/ku-leuven-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ku-leuven-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ku-leuven/lifecycle/ku-leuven-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ku-leuven-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ku-leuven/scopes/ku-leuven-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ku-leuven-scopes.yml
- group: design
  href: https://artifacts.apis.io/ku-leuven/vocabulary/ku-leuven-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ku-leuven-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ku-leuven/vocabulary/ku-leuven-data-services-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ku-leuven-data-services-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ku-leuven/json-ld/ku-leuven-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ku-leuven-context.jsonld
- group: docs
  href: https://artifacts.apis.io/ku-leuven/json-schema/ku-leuven-data-services-search-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ku-leuven-data-services-search-response-schema.json
- group: design
  href: https://artifacts.apis.io/ku-leuven/rules/ku-leuven-rules.yml
  title: ''
  type: Rules
  url: rules/ku-leuven-rules.yml
- group: docs
  href: https://artifacts.apis.io/ku-leuven/ai-preferences/ku-leuven-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ku-leuven-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ku-leuven/data-license/ku-leuven-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ku-leuven-data-license.yml
- group: commercial
  href: https://artifacts.apis.io/ku-leuven/terms/ku-leuven-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ku-leuven-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ku-leuven/privacy/ku-leuven-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ku-leuven-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ku-leuven/eligibility/ku-leuven-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ku-leuven-eligibility.yml
created: '2026-06-03'
description: 'KU Leuven (Katholieke Universiteit Leuven) is a Flemish public research university in Leuven, Belgium, founded in 1425 and ranked in the QS world top 50. Re-profiled on 2026-08-19 with operator attribution settled before anything was saved, it is one of the few universities in this cohort whose machine-readable surface is genuinely its own: every host below resolves inside KU Leuven''s own 134.58.0.0/16 address space, and no Figshare, Elsevier Pure, Ex Libris or Symplectic contract is attributed here. Its central programmable surface is the ICTS Data Services gateway at dataservice.kuleuven.be — an unauthenticated OpenSearch query API over eight public index families covering the staff directory, academic CVs, the organisational chart, the programme guide, research projects, research teams, research infrastructure and job vacancies — documented in Dutch at admin.kuleuven.be and confirmed live returning real records. It also runs the Research Data Repository (RDR), a self-hosted
  Dataverse 6.7.1 installation at rdr.kuleuven.be that serves its own OpenAPI publicly, mints DOIs as DataCite repository client BRVZ.RDR, and exposes OAI-PMH; the Lirias institutional repository exposes a second OAI-PMH endpoint; and idp.kuleuven.be serves SAML 2.0 Shibboleth metadata registered in the Belnet federation with REFEDS SIRTFI and Research & Scholarship assurance. Honest caveats: the 36 RDR entries below are tag-splits of ONE Dataverse deployment, and that contract is upstream open-source Dataverse''s work — KU Leuven operates the deployment and owns the data, it does not author the API. There is no unified developer portal, no self-serve credential anywhere in the estate, no versioning on the data services gateway, and the personal timetable API''s production host does not resolve from the public internet.'
examples:
- key_count: 2
  name: KU Leuven Data Services Error Example
  slug: ku-leuven-data-services-error-example
- key_count: 2
  name: KU Leuven Data Services Search Example
  slug: ku-leuven-data-services-search-example
- key_count: 2
  name: KU Leuven Dataset Example
  slug: ku-leuven-dataset-example
- key_count: 2
  name: KU Leuven Info Version Example
  slug: ku-leuven-info-version-example
- key_count: 2
  name: KU Leuven Organigram Unit Example
  slug: ku-leuven-organigram-unit-example
finops:
- has_sources: true
  method: generated
  name: KU Leuven Finops
  primary_unit: ''
  service_category: Education
  slug: ku-leuven-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ku-leuven.png
json_schemas:
- name: KU Leuven ICTS Data Services Search Response
  property_count: 5
  slug: ku-leuven-data-services-search-response
- name: KU Leuven RDR DataFile
  property_count: 12
  slug: ku-leuven-datafile
- name: KU Leuven RDR Dataset
  property_count: 14
  slug: ku-leuven-dataset
- name: KU Leuven RDR DatasetVersion
  property_count: 13
  slug: ku-leuven-datasetversion
- name: KU Leuven RDR Info Version Response
  property_count: 2
  slug: ku-leuven-info-version
json_structures:
- name: KU Leuven Datafile Structure
  property_count: 11
  slug: ku-leuven-datafile-structure
- name: KU Leuven Dataset Structure
  property_count: 14
  slug: ku-leuven-dataset-structure
- name: KU Leuven Datasetversion Structure
  property_count: 12
  slug: ku-leuven-datasetversion-structure
jsonld:
- class_count: 16
  name: Ku Leuven Context
  property_count: 3
  slug: ku-leuven-context
layout: provider
modified: '2026-10-06'
name: KU Leuven
nav: Providers
network: true
overview: 'KU Leuven publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Access API, Add Files To Dataset API, Add File To Dataset API, and 53 more. Tagged areas include University, Higher Education, Education, Belgium, and Europe.


  The KU Leuven catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  KU Leuven''s developer surface includes engineering blog, API reference, documentation, support, authentication, and 39 more developer resources.'
plans:
- name: KU Leuven Plans Pricing
  plan_count: 2
  slug: ku-leuven-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: KU Leuven Rate Limits
  slug: ku-leuven-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: KU Leuven — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ku-leuven-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: KU Leuven API Rules
  rule_count: 4
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 2
  slug: ku-leuven-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 18.4
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.46
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 17.4
    contract_quality: 49.2
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 18.2
      total: 44
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ku-leuven/ku-leuven-2026-06-20T184201.png
security:
- kind: authentication
  name: KU Leuven Authentication
  slug: ku-leuven-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: KU Leuven Domain Security
  slug: ku-leuven-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: KU Leuven Vulnerability Disclosure
  slug: ku-leuven-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ku-leuven
tags:
- University
- Higher Education
- Education
- Belgium
- Europe
- Flanders
- Research Data
- Research Repository
- Open Data
- Course Catalog
- Identity Federation
- OAI-PMH
- Dataverse
- OpenSearch
- Public Research University
website: https://www.kuleuven.be
---
