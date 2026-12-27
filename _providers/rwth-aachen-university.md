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
    operation_distinctiveness: mostly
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: RWTH Aachen University Agentic Access
  operation_count: 194
  slug: rwth-aachen-university-agentic-access
  summary_line: 194 operations · 47 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: RWTH Publications is the institutional repository providing access to the publication output of RWTH Aachen University. It exposes metadata via the Open Archives Initiative Protocol for Metadata Harve
  name: RWTH Publications OAI-PMH
  slug: publications-oai
- description: 'The RWTH IT Center operates the central Single Sign-On at sso.rwth-aachen.de, offering OAuth2 and OpenID Connect for web and mobile application authorization (Device, Implicit, and Refresh grants) as '
  name: RWTH Single Sign-On (OAuth2 / OpenID Connect / Shibboleth)
  slug: sso
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for admin functionality.
  name: RWTH Aachen University Admin API
  slug: rwth-aachen-university-admin-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the applications profiles.
  name: RWTH Aachen University ApplicationProfile API
  slug: rwth-aachen-university-applicationprofile-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the Binary Large Objects (BLOBs).
  name: RWTH Aachen University Blob API
  slug: rwth-aachen-university-blob-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Controller for generating and downloading project-related reports.
  name: RWTH Aachen University DataHamsterReport API
  slug: rwth-aachen-university-datahamsterreport-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the disciplines.
  name: RWTH Aachen University Discipline API
  slug: rwth-aachen-university-discipline-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Controller for managing storage operations for project resources.
  name: RWTH Aachen University Graph API
  slug: rwth-aachen-university-graph-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Controller for managing metadata version history and retrieval for project resources and graph nodes.
  name: RWTH Aachen University GraphMetadata API
  slug: rwth-aachen-university-graphmetadata-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Controller responsible for accessing and managing RDF metadata content associated with specific graph nodes of a project resource.
  name: RWTH Aachen University GraphMetadataContent API
  slug: rwth-aachen-university-graphmetadatacontent-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the handles.
  name: RWTH Aachen University Handle API
  slug: rwth-aachen-university-handle-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the languages.
  name: RWTH Aachen University Language API
  slug: rwth-aachen-university-language-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the licenses.
  name: RWTH Aachen University License API
  slug: rwth-aachen-university-license-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the maintenances.
  name: RWTH Aachen University Maintenance API
  slug: rwth-aachen-university-maintenance-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the notifications.
  name: RWTH Aachen University Notification API
  slug: rwth-aachen-university-notification-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the organizations.
  name: RWTH Aachen University Organization API
  slug: rwth-aachen-university-organization-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the pids.
  name: RWTH Aachen University Pid API
  slug: rwth-aachen-university-pid-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the projects.
  name: RWTH Aachen University Project API
  slug: rwth-aachen-university-project-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the graphs of projects.
  name: RWTH Aachen University ProjectGraphContent API
  slug: rwth-aachen-university-projectgraphcontent-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the project invitations.
  name: RWTH Aachen University ProjectInvitation API
  slug: rwth-aachen-university-projectinvitation-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the project members.
  name: RWTH Aachen University ProjectMember API
  slug: rwth-aachen-university-projectmember-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the projects.
  name: RWTH Aachen University ProjectPublicationRequest API
  slug: rwth-aachen-university-projectpublicationrequest-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the project quotas.
  name: RWTH Aachen University ProjectQuota API
  slug: rwth-aachen-university-projectquota-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the project resources.
  name: RWTH Aachen University ProjectResource API
  slug: rwth-aachen-university-projectresource-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the resource quotas.
  name: RWTH Aachen University ProjectResourceQuota API
  slug: rwth-aachen-university-projectresourcequota-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the resource types.
  name: RWTH Aachen University ProjectResourceType API
  slug: rwth-aachen-university-projectresourcetype-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the sub-projects.
  name: RWTH Aachen University ProjectSubProjects API
  slug: rwth-aachen-university-projectsubprojects-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the provenance information.
  name: RWTH Aachen University Provenance API
  slug: rwth-aachen-university-provenance-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the publication services.
  name: RWTH Aachen University PublicationAdvisoryService API
  slug: rwth-aachen-university-publicationadvisoryservice-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Controller for generating and downloading project-related reports.
  name: RWTH Aachen University Report API
  slug: rwth-aachen-university-report-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the resources.
  name: RWTH Aachen University Resource API
  slug: rwth-aachen-university-resource-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the graphs of resources.
  name: RWTH Aachen University ResourceGraphContent API
  slug: rwth-aachen-university-resourcegraphcontent-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the gitlab resource types.
  name: RWTH Aachen University ResourceTypeGitLab API
  slug: rwth-aachen-university-resourcetypegitlab-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the roles.
  name: RWTH Aachen University Role API
  slug: rwth-aachen-university-role-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for search.
  name: RWTH Aachen University Search API
  slug: rwth-aachen-university-search-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the current authenticated user.
  name: RWTH Aachen University Self API
  slug: rwth-aachen-university-self-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the current current session.
  name: RWTH Aachen University SelfSession API
  slug: rwth-aachen-university-selfsession-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Provides endpoints for managing blob storage operations for project resources, such as checking existence and deleting files or folders.
  name: RWTH Aachen University Storage API
  slug: rwth-aachen-university-storage-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Provides endpoints for managing raw file content in blob storage for project resources, including downloading, uploading, and updating files.
  name: RWTH Aachen University StorageContent API
  slug: rwth-aachen-university-storagecontent-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the titles.
  name: RWTH Aachen University Title API
  slug: rwth-aachen-university-title-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the terms of services (tos).
  name: RWTH Aachen University Tos API
  slug: rwth-aachen-university-tos-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the file and metadata trees.
  name: RWTH Aachen University Tree API
  slug: rwth-aachen-university-tree-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the users.
  name: RWTH Aachen University User API
  slug: rwth-aachen-university-user-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the user notification opt outs.
  name: RWTH Aachen University UserNotificationOptOut API
  slug: rwth-aachen-university-usernotificationoptout-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the visibilities.
  name: RWTH Aachen University Visibility API
  slug: rwth-aachen-university-visibility-api
- baseURL: https://coscine.rwth-aachen.de/coscine/api/
  baseurl_source: declared
  description: Endpoints for the Endpoints for the vocabularies.
  name: RWTH Aachen University Vocabulary API
  slug: rwth-aachen-university-vocabulary-api
- description: The RWTH IT Center self-hosts a GitLab instance at git.rwth-aachen.de used across the university's institutes, and it is also where Coscine itself is developed. The GitLab REST API v4 is reachable and
  name: RWTH GitLab REST API (self-hosted)
  slug: gitlab
- baseURL: https://publications.rwth-aachen.de/oai2d
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for the resource types.
  name: RWTH Aachen University Resource Type API
  slug: rwth-aachen-university-resource-type-api
- baseURL: https://publications.rwth-aachen.de/oai2d
  baseurl_source: declared
  description: Endpoints for the api tokens of a user.
  name: RWTH Aachen University Self API Token API
  slug: rwth-aachen-university-self-api-token-api
- baseURL: https://publications.rwth-aachen.de/oai2d
  baseurl_source: declared
  conformant_ops: 3
  description: Endpoints for system status messages.
  name: RWTH Aachen University System Status API
  slug: rwth-aachen-university-system-status-api
artifact_total: 174
collections:
- collection_type: open
  name: Coscine Web Admin API
  slug: open-rwth-aachen-university-admin-api
- collection_type: open
  name: Coscine Web Admin ApplicationProfile API
  slug: open-rwth-aachen-university-applicationprofile-api
- collection_type: open
  name: Coscine Web Admin Blob API
  slug: open-rwth-aachen-university-blob-api
- collection_type: open
  name: Coscine Web Admin DataHamsterReport API
  slug: open-rwth-aachen-university-datahamsterreport-api
- collection_type: open
  name: Coscine Web Admin Discipline API
  slug: open-rwth-aachen-university-discipline-api
- collection_type: open
  name: Coscine Web Admin Graph API
  slug: open-rwth-aachen-university-graph-api
- collection_type: open
  name: Coscine Web Admin GraphMetadata API
  slug: open-rwth-aachen-university-graphmetadata-api
- collection_type: open
  name: Coscine Web Admin GraphMetadataContent API
  slug: open-rwth-aachen-university-graphmetadatacontent-api
- collection_type: open
  name: Coscine Web Admin Handle API
  slug: open-rwth-aachen-university-handle-api
- collection_type: open
  name: Coscine Web Admin Language API
  slug: open-rwth-aachen-university-language-api
- collection_type: open
  name: Coscine Web Admin License API
  slug: open-rwth-aachen-university-license-api
- collection_type: open
  name: Coscine Web Admin Maintenance API
  slug: open-rwth-aachen-university-maintenance-api
- collection_type: open
  name: Coscine Web Admin Notification API
  slug: open-rwth-aachen-university-notification-api
- collection_type: open
  name: Coscine Web Admin Organization API
  slug: open-rwth-aachen-university-organization-api
- collection_type: open
  name: Coscine Web Admin Pid API
  slug: open-rwth-aachen-university-pid-api
- collection_type: open
  name: Coscine Web Admin Project API
  slug: open-rwth-aachen-university-project-api
- collection_type: open
  name: Coscine Web Admin ProjectGraphContent API
  slug: open-rwth-aachen-university-projectgraphcontent-api
- collection_type: open
  name: Coscine Web Admin ProjectInvitation API
  slug: open-rwth-aachen-university-projectinvitation-api
- collection_type: open
  name: Coscine Web Admin ProjectMember API
  slug: open-rwth-aachen-university-projectmember-api
- collection_type: open
  name: Coscine Web Admin ProjectPublicationRequest API
  slug: open-rwth-aachen-university-projectpublicationrequest-api
- collection_type: open
  name: Coscine Web Admin ProjectQuota API
  slug: open-rwth-aachen-university-projectquota-api
- collection_type: open
  name: Coscine Web Admin ProjectResource API
  slug: open-rwth-aachen-university-projectresource-api
- collection_type: open
  name: Coscine Web Admin ProjectResourceQuota API
  slug: open-rwth-aachen-university-projectresourcequota-api
- collection_type: open
  name: Coscine Web Admin ProjectResourceType API
  slug: open-rwth-aachen-university-projectresourcetype-api
- collection_type: open
  name: Coscine Web Admin ProjectSubProjects API
  slug: open-rwth-aachen-university-projectsubprojects-api
- collection_type: open
  name: Coscine Web Admin Provenance API
  slug: open-rwth-aachen-university-provenance-api
- collection_type: open
  name: Coscine Web Admin PublicationAdvisoryService API
  slug: open-rwth-aachen-university-publicationadvisoryservice-api
- collection_type: open
  name: Coscine Web Admin Report API
  slug: open-rwth-aachen-university-report-api
- collection_type: open
  name: Coscine Web Admin Resource API
  slug: open-rwth-aachen-university-resource-api
- collection_type: open
  name: Coscine Web Admin ResourceGraphContent API
  slug: open-rwth-aachen-university-resourcegraphcontent-api
- collection_type: open
  name: Coscine Web Admin ResourceType API
  slug: open-rwth-aachen-university-resourcetype-api
- collection_type: open
  name: Coscine Web Admin ResourceTypeGitLab API
  slug: open-rwth-aachen-university-resourcetypegitlab-api
- collection_type: open
  name: Coscine Web Admin Role API
  slug: open-rwth-aachen-university-role-api
- collection_type: open
  name: Coscine Web Admin Search API
  slug: open-rwth-aachen-university-search-api
- collection_type: open
  name: Coscine Web Admin Self API
  slug: open-rwth-aachen-university-self-api
- collection_type: open
  name: Coscine Web Admin SelfApiToken API
  slug: open-rwth-aachen-university-selfapitoken-api
- collection_type: open
  name: Coscine Web Admin SelfSession API
  slug: open-rwth-aachen-university-selfsession-api
- collection_type: open
  name: Coscine Web Admin Storage API
  slug: open-rwth-aachen-university-storage-api
- collection_type: open
  name: Coscine Web Admin StorageContent API
  slug: open-rwth-aachen-university-storagecontent-api
- collection_type: open
  name: Coscine Web Admin SystemStatus API
  slug: open-rwth-aachen-university-systemstatus-api
- collection_type: open
  name: Coscine Web Admin Title API
  slug: open-rwth-aachen-university-title-api
- collection_type: open
  name: Coscine Web Admin Tos API
  slug: open-rwth-aachen-university-tos-api
- collection_type: open
  name: Coscine Web Admin Tree API
  slug: open-rwth-aachen-university-tree-api
- collection_type: open
  name: Coscine Web Admin User API
  slug: open-rwth-aachen-university-user-api
- collection_type: open
  name: Coscine Web Admin UserNotificationOptOut API
  slug: open-rwth-aachen-university-usernotificationoptout-api
- collection_type: open
  name: Coscine Web Admin Visibility API
  slug: open-rwth-aachen-university-visibility-api
- collection_type: open
  name: Coscine Web Admin Vocabulary API
  slug: open-rwth-aachen-university-vocabulary-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.rwth-aachen.de/go/id/a/?lidx=1
- group: company
  title: ''
  type: BlogRSS
  url: https://www.rwth-aachen.de/cms/root/Die-RWTH/Aktuell/~uma/Pressemitteilungen/lidx/1/?rss=1&dateid=1
- group: other
  href: https://artifacts.apis.io/rwth-aachen-university/capabilities/rwth-aachen-university-capability-edges.yml
  title: RWTH Aachen University Business Capability Map
  type: CapabilityMap
  url: capabilities/rwth-aachen-university-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rwth-aachen-university/agentic-access/rwth-aachen-university-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rwth-aachen-university-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rwth-aachen-university/security/rwth-aachen-university-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rwth-aachen-university-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rwth-aachen-university/security/rwth-aachen-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rwth-aachen-university-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rwth-aachen-university/authentication/rwth-aachen-university-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rwth-aachen-university-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.rwth-aachen.de/
- group: build
  title: ''
  type: SourceCode
  url: https://git.rwth-aachen.de/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/rwth-aachen-university/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.itc.rwth-aachen.de/
- group: commercial
  href: https://artifacts.apis.io/rwth-aachen-university/plans/rwth-aachen-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rwth-aachen-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rwth-aachen-university/rate-limits/rwth-aachen-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rwth-aachen-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rwth-aachen-university/finops/rwth-aachen-university-finops.yml
  title: ''
  type: FinOps
  url: finops/rwth-aachen-university-finops.yml
- group: other
  href: https://artifacts.apis.io/rwth-aachen-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coscine.de/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coscine.de/en/api/api/
- group: docs
  title: ''
  type: OpenAPI
  url: https://coscine.rwth-aachen.de/coscine/api/swagger/v2/swagger.json
- group: other
  title: ''
  type: ResearchRepository
  url: https://publications.rwth-aachen.de/
- group: other
  title: ''
  type: IdentityFederation
  url: https://sso.rwth-aachen.de/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://hpc.itc.rwth-aachen.de/
- group: design
  href: https://artifacts.apis.io/rwth-aachen-university/conformance/rwth-aachen-university-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rwth-aachen-university-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.coscine.de/en/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rwth-aachen.de/cms/root/Footer/Services/~cesv/Datenschutzerklaerung/lidx/1/
- group: operate
  title: ''
  type: Support
  url: https://help.itc.rwth-aachen.de/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.rwth-aachen.de/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/rwth-aachen-university/terms/rwth-aachen-university-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rwth-aachen-university-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rwth-aachen-university/privacy/rwth-aachen-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rwth-aachen-university-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/rwth-aachen-university/data-license/rwth-aachen-university-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rwth-aachen-university-data-license.yml
created: '2026-06-03'
description: 'RWTH Aachen University (Rheinisch-Westfaelische Technische Hochschule Aachen) is Germany''s largest technical university and a member of the TU9 alliance of leading German institutes of technology. Unusually for a university, its principal programmable surface is genuinely its own engineering rather than a vendor contract running under its name: Coscine, the FAIR research data management platform built and operated by the IT Center, publishes a 132-path OpenAPI 3.0.1 contract at coscine.rwth-aachen.de whose servers[], contact (servicedesk@rwth-aachen.de) and terms all resolve to RWTH. Alongside it the University Library operates a live OAI-PMH 2.0 endpoint for RWTH Publications, and the IT Center runs a Shibboleth Identity Provider publishing signed SAML 2.0 metadata plus an OpenID Connect discovery document — an identity federation surface that is institution-operated by definition and rarely catalogued. The IT Center also self-hosts GitLab at git.rwth-aachen.de, whose REST
  API is reachable but is GitLab''s contract rather than RWTH''s. There is no central developer portal, no open data portal (data./opendata./api.rwth-aachen.de do not resolve), and no institution-authored course catalog or campus-life API. Every surface recorded here carries an x-operator; none of them is a vendor contract misattributed to the institution.'
examples:
- key_count: 2
  name: RWTH Aachen University Get Project Example
  slug: rwth-aachen-university-get-project-example
- key_count: 2
  name: RWTH Aachen University Get Resource Example
  slug: rwth-aachen-university-get-resource-example
finops:
- has_sources: true
  method: generated
  name: RWTH Aachen University Finops
  primary_unit: ''
  service_category: Education
  slug: rwth-aachen-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rwth-aachen-university.png
json_schemas:
- name: ApiTokenDto
  property_count: 6
  slug: rwth-aachen-university-apitoken
- name: ApplicationProfileDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-application-profile-dto-paged-response
- name: ApplicationProfileDtoResponse
  property_count: 4
  slug: rwth-aachen-university-application-profile-dto-response
- name: ApplicationProfileForCreationDtoResponse
  property_count: 4
  slug: rwth-aachen-university-application-profile-for-creation-dto-response
- name: ApplicationProfileForCreationDto
  property_count: 3
  slug: rwth-aachen-university-application-profile-for-creation-dto
- name: DataHamsterKpiDtoIEnumerableResponse
  property_count: 4
  slug: rwth-aachen-university-data-hamster-kpi-dto-ienumerable-response
- name: DataHamsterKpiDtoResponse
  property_count: 4
  slug: rwth-aachen-university-data-hamster-kpi-dto-response
- name: DisciplineDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-discipline-dto-paged-response
- name: DisciplineDtoResponse
  property_count: 4
  slug: rwth-aachen-university-discipline-dto-response
- name: FileTreeDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-file-tree-dto-paged-response
- name: GitlabBranchDtoIEnumerableResponse
  property_count: 4
  slug: rwth-aachen-university-gitlab-branch-dto-ienumerable-response
- name: GitlabProjectDtoIEnumerableResponse
  property_count: 4
  slug: rwth-aachen-university-gitlab-project-dto-ienumerable-response
- name: GitlabProjectDtoResponse
  property_count: 4
  slug: rwth-aachen-university-gitlab-project-dto-response
- name: HandleDtoResponse
  property_count: 4
  slug: rwth-aachen-university-handle-dto-response
- name: HandleForUpdateDto
  property_count: 1
  slug: rwth-aachen-university-handle-for-update-dto
- name: LanguageDtoIEnumerableResponse
  property_count: 4
  slug: rwth-aachen-university-language-dto-ienumerable-response
- name: LanguageDtoResponse
  property_count: 4
  slug: rwth-aachen-university-language-dto-response
- name: LicenseDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-license-dto-paged-response
- name: LicenseDtoResponse
  property_count: 4
  slug: rwth-aachen-university-license-dto-response
- name: MaintenanceDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-maintenance-dto-paged-response
- name: MetadataVersionNodeDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-metadata-version-node-dto-paged-response
- name: MetadataVersionNodeDtoResponse
  property_count: 4
  slug: rwth-aachen-university-metadata-version-node-dto-response
- name: NotificationDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-notification-dto-paged-response
- name: NotificationDtoResponse
  property_count: 4
  slug: rwth-aachen-university-notification-dto-response
- name: OrganizationDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-organization-dto-paged-response
- name: OrganizationDtoResponse
  property_count: 4
  slug: rwth-aachen-university-organization-dto-response
- name: PidDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-pid-dto-paged-response
- name: PidDtoResponse
  property_count: 4
  slug: rwth-aachen-university-pid-dto-response
- name: PidRequestDto
  property_count: 4
  slug: rwth-aachen-university-pid-request-dto
- name: ProjectInvitationDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-project-invitation-dto-paged-response
- name: ProjectInvitationDtoResponse
  property_count: 4
  slug: rwth-aachen-university-project-invitation-dto-response
- name: ProjectInvitationForProjectManipulationDto
  property_count: 2
  slug: rwth-aachen-university-project-invitation-for-project-manipulation-dto
- name: ProjectInvitationResolveDto
  property_count: 1
  slug: rwth-aachen-university-project-invitation-resolve-dto
- name: ProjectPublicationRequestDtoResponse
  property_count: 4
  slug: rwth-aachen-university-project-publication-request-dto-response
- name: ProjectQuotaDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-project-quota-dto-paged-response
- name: ProjectQuotaDtoResponse
  property_count: 4
  slug: rwth-aachen-university-project-quota-dto-response
- name: ProjectQuotaForUpdateDto
  property_count: 2
  slug: rwth-aachen-university-project-quota-for-update-dto
- name: ProjectRoleDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-project-role-dto-paged-response
- name: ProjectRoleDtoResponse
  property_count: 4
  slug: rwth-aachen-university-project-role-dto-response
- name: ProjectRoleForProjectCreationDto
  property_count: 2
  slug: rwth-aachen-university-project-role-for-project-creation-dto
- name: ProjectRoleForProjectManipulationDto
  property_count: 1
  slug: rwth-aachen-university-project-role-for-project-manipulation-dto
- name: ProjectDto
  property_count: 15
  slug: rwth-aachen-university-project
- name: ProvenanceDtoResponse
  property_count: 4
  slug: rwth-aachen-university-provenance-dto-response
- name: ProvenanceForUpdateDto
  property_count: 7
  slug: rwth-aachen-university-provenance-for-update-dto
- name: PublicationAdvisoryServiceDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-publication-advisory-service-dto-paged-response
- name: PublicationRequestForCreationDto
  property_count: 3
  slug: rwth-aachen-university-publication-request-for-creation-dto
- name: ResourceQuotaDtoResponse
  property_count: 4
  slug: rwth-aachen-university-resource-quota-dto-response
- name: ResourceDto
  property_count: 18
  slug: rwth-aachen-university-resource
- name: ResourceTypeInformationDtoIEnumerableResponse
  property_count: 4
  slug: rwth-aachen-university-resource-type-information-dto-ienumerable-response
- name: RoleDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-role-dto-paged-response
- name: RoleDtoResponse
  property_count: 4
  slug: rwth-aachen-university-role-dto-response
- name: SearchResultDtoPagedSearchResponse
  property_count: 6
  slug: rwth-aachen-university-search-result-dto-paged-search-response
- name: StorageDataHamsterKpiDtoResponse
  property_count: 4
  slug: rwth-aachen-university-storage-data-hamster-kpi-dto-response
- name: StorageNodeDtoPagedResponse
  property_count: 5
  slug: rwth-aachen-university-storage-node-dto-paged-response
- name: StorageNodeDtoResponse
  property_count: 4
  slug: rwth-aachen-university-storage-node-dto-response
- name: TermsOfServiceDtoResponse
  property_count: 4
  slug: rwth-aachen-university-terms-of-service-dto-response
- name: TitleDtoIEnumerableResponse
  property_count: 4
  slug: rwth-aachen-university-title-dto-ienumerable-response
- name: TitleDtoResponse
  property_count: 4
  slug: rwth-aachen-university-title-dto-response
- name: UserDtoResponse
  property_count: 4
  slug: rwth-aachen-university-user-dto-response
- name: UserForUpdateDto
  property_count: 7
  slug: rwth-aachen-university-user-for-update-dto
- name: UserMergeDtoResponse
  property_count: 4
  slug: rwth-aachen-university-user-merge-dto-response
- name: UserProjectRoleCountDtoResponse
  property_count: 4
  slug: rwth-aachen-university-user-project-role-count-dto-response
- name: UserTermsOfServiceAcceptDto
  property_count: 1
  slug: rwth-aachen-university-user-terms-of-service-accept-dto
json_structures:
- name: RWTH Aachen University Project Structure
  property_count: 14
  slug: rwth-aachen-university-project-structure
- name: RWTH Aachen University Resource Structure
  property_count: 15
  slug: rwth-aachen-university-resource-structure
jsonld:
- class_count: 20
  name: Rwth Aachen University Context
  property_count: 8
  slug: rwth-aachen-university-context
layout: provider
modified: '2026-10-06'
name: RWTH Aachen University
nav: Providers
network: true
overview: 'RWTH Aachen University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Admin API, ApplicationProfile API, Blob API, and 47 more. Tagged areas include Education, Higher Education, University, Technical University, and Research Data.


  The RWTH Aachen University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RWTH Aachen University''s developer surface includes engineering blog, authentication, documentation, API reference, support, and 24 more developer resources.'
plans:
- name: RWTH Aachen University Plans Pricing
  plan_count: 2
  slug: rwth-aachen-university-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: RWTH Aachen University Rate Limits
  slug: rwth-aachen-university-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RWTH Aachen University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rwth-aachen-university-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 6
  extends: []
  name: RWTH Aachen University API Rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: rwth-aachen-university-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 18.4
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.95
  coverage:
    artifact_dirs: 29
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 71.6
    developer_ergonomics: 44.2
    discoverability: 76.8
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 47
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rwth-aachen-university/rwth-aachen-university-2026-06-20T193306.png
security:
- kind: authentication
  name: RWTH Aachen University Authentication
  slug: rwth-aachen-university-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: RWTH Aachen University Domain Security
  slug: rwth-aachen-university-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RWTH Aachen University Vulnerability Disclosure
  slug: rwth-aachen-university-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rwth-aachen-university
tags:
- Education
- Higher Education
- University
- Technical University
- Research Data
- Research Repository
- Open Access
- Identity Federation
- Research Computing
- OAI-PMH
- TU9
- Germany
- Europe
website: https://www.rwth-aachen.de/
---
