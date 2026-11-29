---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 175
  human_in_the_loop: 5
  name: Visier Agentic Access
  operation_count: 366
  slug: visier-agentic-access
  summary_line: 366 operations · 175 acting · 5 human-in-the-loop
api_count: 9
apis:
- description: Visier's hosted Model Context Protocol server, exposing Vee (natural-language workforce question answering) and structured data-query tools to MCP clients such as Claude Desktop and Cursor over HTTPS/
  name: Visier Query MCP Server
  slug: query-mcp
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create, retrieve, update, and delete analytic objects in your analytic model. You can create, update, and delete one or more analytic objects in an API call. The supported analytic objects are <em>sub
  name: Visier Analytic Objects V2 API
  slug: visier-analyticobjectsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Get benchmark values.
  name: Visier Benchmarks API
  slug: visier-benchmarks-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create, retrieve, update, and delete concepts in your analytic model. You can create, update, and delete one or more concepts in an API call.
  name: Visier Concepts V2 API
  slug: visier-conceptsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage your consolidated analytics (CA) tenants in Visier, such as retrieving the details of CA tenants, creating CA tenants, adding or deleting source tenants from CA tenants, and excluding sources f
  name: Visier Consolidated Analytics API
  slug: visier-consolidatedanalytics-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Initiate and manage jobs, included or excluded data, and data connector credentials. Administrating tenant users can manage jobs and data for their analytic tenants.
  name: Visier Data And Job Handling API
  slug: visier-dataandjobhandling-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage data export connectors and credentials, and run data export connector jobs. Data export connectors send Visier data to external systems, such as Databricks or Snowflake. Use these APIs to manag
  name: Visier Data Export Connectors API
  slug: visier-dataexportconnectorsapi-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Send raw or untransformed data to Visier. After we receive the data, Visier runs business rules to transform your data into the expected format for the existing mappings. <br>**Note:** <em>This API is
  name: Visier Data Intake API
  slug: visier-dataintake-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Export Visier data version information, such as tables, columns, and file information, in CSV format. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way with
  name: Visier Data Version Export API
  slug: visier-dataversionexport-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Discover dimensions and members. A dimension organizes unique values of an attribute into a list or a hierarchical structure of members. The structure can be navigated to discover the members, and the
  name: Visier Dimensions API
  slug: visier-dimensions-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create, retrieve, update, and delete dimensions in your analytic model. You can create, update, and delete one or more dimensions in an API call. <br>**Note:** <em>This API is in **alpha**. While in a
  name: Visier Dimensions V2 API
  slug: visier-dimensionsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use the Direct Data Intake API to load data directly into Visier objects. These objects can be delivered as part of Visier Blueprint, locally modified objects, or even completely custom objects. Objec
  name: Visier Direct Data Intake API
  slug: visier-directdataintake-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage the list of user email address domains that are allowed in your tenant. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way without notice; functionali
  name: Visier Email Domains API
  slug: visier-emaildomains-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Access over 3,300 standard jobs and get complete details in 27 languages, such as alternative titles, descriptions, and skills.
  name: Visier Jobs Library API
  slug: visier-jobs-library-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create, retrieve, update, and delete simple and derived metrics in your analytic model. A simple metric is a metric based on one or more analytic objects. A derived metric is a metric based on a simpl
  name: Visier Metrics V2 API
  slug: visier-metricsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage objects in your analytic model.
  name: Visier Object Configuration API
  slug: visier-objectconfiguration-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Manage permissions in Visier, such as retrieving the details of a permission, content package, or data access set, creating new permissions and data access sets, and updating or deleting permissions. '
  name: Visier Permissions API
  slug: visier-permissions-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage your personalized alerts in Visier. Alerts notify you if a metric exceeds your defined threshold. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way w
  name: Visier Personalized Alerts API
  slug: visier-personalizedalerts-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: The Pretty Good Privacy (PGP) Keys API generates key pairs and provides a public key to encrypt data that you send to Visier. PGP encryption adds an additional layer of security against data disclosur
  name: Visier PGP Keys API
  slug: visier-pgpkeys-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage collaboration projects in your plans, including actions such as consolidating and reopening subplans.
  name: Visier Plan Administration API
  slug: visier-planadministration-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Send data directly to your plan's scenario and optionally add or remove rows from your plan.
  name: Visier Plan Data Load API
  slug: visier-plandataload-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Retrieve details about planning events such as member promotions and row changes.
  name: Visier Plan Events API
  slug: visier-planevents-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use this API to retrieve information about data versions that were published to production. In Visier, production is the version of Visier available to your end users.
  name: Visier Production Versions API
  slug: visier-productionversions-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage the profiles assigned to users, such as assigning or removing a profile from a list of users and retrieving profile details. Administrating tenant users can manage profiles at the administratin
  name: Visier Profiles API
  slug: visier-profiles-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create projects, publish projects, and retrieve project details.
  name: Visier Projects API
  slug: visier-projects-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage the Visier product release versions for your tenants. <br>**Note:** <em>This API is available for Embedded Partners.</em> <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may ch
  name: Visier Release Version Configuration API
  slug: visier-releaseversionconfiguration-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Create, retrieve, delete, copy, and download reports. <br>**Note**: This API is available for Embedded Partners. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaki'
  name: Visier Reporting API
  slug: visier-reporting-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Search for documents, such as analyses, in Visier. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way without notice; functionality may be removed, and no de
  name: Visier Search API
  slug: visier-search-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Manage your sidecar solution's configuration. A sidecar solution is a unique solution built using the Visier platform, such as Smart Compensation. Use this API to retrieve the current settings, update
  name: Visier Sidecar Solutions API
  slug: visier-sidecarsolutions-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Access over 14,000 skills and get complete skill details in 27 languages, such as alternative titles, descriptions, and hierarchies.
  name: Visier Skills Library API
  slug: visier-skills-library-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Download a tenants source files. <br>**Note:** <em>This API is in **alpha**. While in alpha, APIs may change in a breaking way without notice; functionality may be removed, and no deprecation notices '
  name: Visier Source Files Download API
  slug: visier-sourcefilesdownload-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Export and import sources in Visier. <br>**Note:** <em>This API is in **beta**. While in beta, APIs are interface-stable and implementation may change without notice. Rarely, interface changes may occ
  name: Visier Sources API
  slug: visier-sources-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use row-based management for your source data in Visier. The Table Source API supports direct SQL-based data modifications, eliminating concerns about file management or override behavior. Use the API
  name: Visier Table Source API
  slug: visier-tablesource-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Create analytic tenants, retrieve tenant information, and validate metric values.
  name: Visier Tenants V1 API
  slug: visier-tenantsv1-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Create analytic tenants, deprovision tenants, retrieve tenant information, and update tenant information. Tenants V2 improves upon Tenants V1 in the following ways: * Programmatically assign a Home an'
  name: Visier Tenants V2 API
  slug: visier-tenantsv2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Manage Vee v2 instructions and safeguards for a tenant. Instructions guide Vee''s behavior when responding to queries. Safeguards prevent Vee from responding to certain types of queries. <br>**Note:** '
  name: Visier Vee Configuration API
  slug: visier-veeconfiguration-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use Vee through Visier APIs, such as asking questions, submitting feedback, and getting sample questions.
  name: Visier Vee V1 API
  slug: visier-veev1-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: Use Vee through Visier APIs, such as getting sample questions. Vee V2 improves upon Vee V1 by aligning response field names with the Vee UI.
  name: Visier Vee V2 API
  slug: visier-veev2-api
- baseURL: https://{vanity_name}.api.visier.io
  baseurl_source: declared
  description: 'Create, manage, and retrieve webhook definitions. Use webhooks to register your own HTTPS endpoints with Visier and listen for specific events. When these events occur, Visier sends an API request to '
  name: Visier Webhooks API
  slug: visier-webhooks-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Request an authentication token through OAuth 2.0 with Open ID Connect (OIDC). With OAuth 2.0 with OIDC, use an OAuth 2.0 grant to request an authentication token. The response returns a JSON Web Toke
  name: Visier O Auth2 API
  slug: visier-oauth2-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Request an authentication token through basic authentication. With basic authentication, use your username and password to request a secure token. The response returns an ASID token that you can use i
  name: Visier Basic Authentication API
  slug: visier-basic-authentication-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Discover the objects that make up your Visier solution and provide detailed information on the object's schema. You can retrieve detailed information about objects in Visier by retrieving a list of al
  name: Visier Data Model API
  slug: visier-data-model-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Query against your data in Visier to get aggregate and list data.
  name: Visier Data Query API
  slug: visier-data-query-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Send data files to Visier. After we receive the data, Visier starts a receiving job and a processing job to process the data.
  name: Visier Data Upload API
  slug: visier-data-upload-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: 'Manage the encryption keys in your Visier tenant. Administrating tenants can specify the tenant in which to manage keys using the `TargetTenantID` header. For PGP keys, see `/v1/api/pgp-keys`. **Note:'
  name: Visier Encryption Keys API
  slug: visier-encryption-keys-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage the IP addresses that can call Visier APIs. **Note:** This API is in **alpha**. While in alpha, APIs may change in a breaking way without notice; functionality may be removed, and no deprecatio
  name: Visier Network Subnets API
  slug: visier-network-subnets-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Check the health and status of Visier's platform and services.
  name: Visier System Status API
  slug: visier-system-status-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage user groups in Visier, such as creating, updating, and deleting user groups in bulk.
  name: Visier User Groups V2 API
  slug: visier-user-groups-v2-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage users within an organization, such as assigning permissions to users and retrieving user permission assignments and application logs. **Tip:** Visier recommends that administrating tenant users
  name: Visier Users V1 API
  slug: visier-users-v1-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage users in bulk, such as creating, updating, and deleting many users. **Tip:** Visier recommends that administrating tenant users focus primarily on managing users at the administrating tenant le
  name: Visier Users V2 API
  slug: visier-users-v2-api
- baseURL: https://{vanity_name}.app.visier.com/visier-query-mcp
  baseurl_source: declared
  description: Manage users within an organization. Users V3 offers the ability to update or insert (upsert) a user.
  name: Visier Users V3 API
  slug: visier-users-v3-api
artifact_total: 118
asyncapis:
- description: ''
  name: Visier Webhooks
  slug: visier-webhooks
collections:
- collection_type: open
  name: Visier Analytic Model Analytic Objects V2 API
  slug: open-visier-analyticobjectsv2-api
- collection_type: open
  name: Visier Authentication Basic Authentication API
  slug: open-visier-basicauthentication-api
- collection_type: open
  name: Compensation Benchmarks API
  slug: open-visier-benchmarks-api
- collection_type: open
  name: Visier Analytic Model Concepts V2 API
  slug: open-visier-conceptsv2-api
- collection_type: open
  name: Visier Administration Consolidated Analytics API
  slug: open-visier-consolidatedanalytics-api
- collection_type: open
  name: Visier Data In Data And Job Handling API
  slug: open-visier-dataandjobhandling-api
- collection_type: open
  name: Visier Data Out Data Export Connectors API API
  slug: open-visier-dataexportconnectorsapi-api
- collection_type: open
  name: Visier Data In Data Intake API
  slug: open-visier-dataintake-api
- collection_type: open
  name: Visier Analytic Model Data Model API
  slug: open-visier-datamodel-api
- collection_type: open
  name: Visier Data Out Data Query API
  slug: open-visier-dataquery-api
- collection_type: open
  name: Visier Data In Data Upload API
  slug: open-visier-dataupload-api
- collection_type: open
  name: Visier Data Out Data Version Export API
  slug: open-visier-dataversionexport-api
- collection_type: open
  name: Compensation Benchmarks Dimensions API
  slug: open-visier-dimensions-api
- collection_type: open
  name: Visier Analytic Model Dimensions V2 API
  slug: open-visier-dimensionsv2-api
- collection_type: open
  name: Visier Data In Direct Data Intake API
  slug: open-visier-directdataintake-api
- collection_type: open
  name: Visier Administration Email Domains API
  slug: open-visier-emaildomains-api
- collection_type: open
  name: Visier Administration Encryption Keys API
  slug: open-visier-encryptionkeys-api
- collection_type: open
  name: Skills Intelligence Engine Jobs Library API
  slug: open-visier-jobs-library-api
- collection_type: open
  name: Visier Analytic Model Metrics V2 API
  slug: open-visier-metricsv2-api
- collection_type: open
  name: Visier Administration Network Subnets API
  slug: open-visier-networksubnets-api
- collection_type: open
  name: Visier Authentication O Auth2 API
  slug: open-visier-oauth2-api
- collection_type: open
  name: Visier Analytic Model Object Configuration API
  slug: open-visier-objectconfiguration-api
- collection_type: open
  name: Visier Administration Permissions API
  slug: open-visier-permissions-api
- collection_type: open
  name: Visier Analytic Model Personalized Alerts API
  slug: open-visier-personalizedalerts-api
- collection_type: open
  name: Visier Data In PGP Keys API
  slug: open-visier-pgpkeys-api
- collection_type: open
  name: Visier Planning Public Plan Administration API
  slug: open-visier-planadministration-api
- collection_type: open
  name: Visier Planning Public Plan Data Load API
  slug: open-visier-plandataload-api
- collection_type: open
  name: Visier Planning Public Plan Events API
  slug: open-visier-planevents-api
- collection_type: open
  name: Visier Administration Production Versions API
  slug: open-visier-productionversions-api
- collection_type: open
  name: Visier Administration Profiles API
  slug: open-visier-profiles-api
- collection_type: open
  name: Visier Administration Projects API
  slug: open-visier-projects-api
- collection_type: open
  name: Visier Administration Release Version Configuration API
  slug: open-visier-releaseversionconfiguration-api
- collection_type: open
  name: Visier Data Out Reporting API
  slug: open-visier-reporting-api
- collection_type: open
  name: Visier Data Out Search API
  slug: open-visier-search-api
- collection_type: open
  name: Visier Administration Sidecar Solutions API
  slug: open-visier-sidecarsolutions-api
- collection_type: open
  name: Skills Intelligence Engine Skills Library API
  slug: open-visier-skills-library-api
- collection_type: open
  name: Visier Data Out Source Files Download API
  slug: open-visier-sourcefilesdownload-api
- collection_type: open
  name: Visier Administration Sources API
  slug: open-visier-sources-api
- collection_type: open
  name: Visier Administration System Status API
  slug: open-visier-systemstatus-api
- collection_type: open
  name: Visier Data In Table Source API
  slug: open-visier-tablesource-api
- collection_type: open
  name: Visier Administration Tenants V1 API
  slug: open-visier-tenantsv1-api
- collection_type: open
  name: Visier Administration Tenants V2 API
  slug: open-visier-tenantsv2-api
- collection_type: open
  name: Visier Administration User Groups V2 API
  slug: open-visier-usergroupsv2-api
- collection_type: open
  name: Visier Administration Users V1 API
  slug: open-visier-usersv1-api
- collection_type: open
  name: Visier Administration Users V2 API
  slug: open-visier-usersv2-api
- collection_type: open
  name: Visier Administration Users V3 API
  slug: open-visier-usersv3-api
- collection_type: open
  name: Visier Administration Vee Configuration API
  slug: open-visier-veeconfiguration-api
- collection_type: open
  name: Visier Data Out Vee V1 API
  slug: open-visier-veev1-api
- collection_type: open
  name: Visier Data Out Vee V2 API
  slug: open-visier-veev2-api
- collection_type: open
  name: Visier Webhooks API
  slug: open-visier-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.visier.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/visier/capabilities/visier-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/visier-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/visier/overlays/visier-administration-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/visier-administration-apis-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.visier.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.visier.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.visier.com/developer/Default.htm
- group: docs
  title: ''
  type: APIReference
  url: https://docs.visier.com/developer/apis/apis.htm
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.visier.com/developer/apis/apis-get-started-home.htm
- group: operate
  title: ''
  type: Support
  url: https://my.visier.com/csm?id=community_home
- group: company
  title: ''
  type: Blog
  url: https://www.visier.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/visier
- group: start
  title: ''
  type: SignUp
  url: https://www.visier.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.visier.com/terms-of-use-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.visier.com/privacy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/visier-alpine?tab=collections
- group: operate
  title: ''
  type: StatusPage
  url: https://status.visier.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.visier.com/developer/apis/version-control.htm
- group: operate
  href: https://artifacts.apis.io/visier/changelog/visier-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/visier-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.visier.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/visier/security/visier-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/visier-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.visier.com/trust/compliance/
- group: build
  href: https://artifacts.apis.io/visier/cli/visier-cli.yml
  title: ''
  type: CLI
  url: cli/visier-cli.yml
- group: start
  href: https://artifacts.apis.io/visier/sandbox/visier-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/visier-sandbox.yml
- group: design
  href: https://artifacts.apis.io/visier/components/visier-components.yml
  title: ''
  type: Components
  url: components/visier-components.yml
- group: build
  href: https://artifacts.apis.io/visier/packages/visier-packages.yml
  title: ''
  type: Packages
  url: packages/visier-packages.yml
- group: build
  href: https://artifacts.apis.io/visier/packages/visier-packages.yml
  title: ''
  type: SDKs
  url: packages/visier-packages.yml
- group: agent
  href: https://artifacts.apis.io/visier/well-known/visier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/visier-well-known.yml
- group: auth
  href: https://artifacts.apis.io/visier/well-known/visier-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/visier-security.txt
- group: agent
  href: https://artifacts.apis.io/visier/llms/visier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/visier-llms.txt
- group: auth
  href: https://artifacts.apis.io/visier/authentication/visier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/visier-authentication.yml
- group: auth
  href: https://artifacts.apis.io/visier/scopes/visier-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/visier-scopes.yml
- group: design
  href: https://artifacts.apis.io/visier/conventions/visier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/visier-conventions.yml
- group: operate
  href: https://artifacts.apis.io/visier/rate-limits/visier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/visier-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/visier/errors/visier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/visier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/visier/lifecycle/visier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/visier-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/visier/conformance/visier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/visier-conformance.yml
- group: design
  href: https://artifacts.apis.io/visier/data-model/visier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/visier-data-model.yml
- group: auth
  href: https://artifacts.apis.io/visier/security/visier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/visier-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/visier/security/visier-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/visier-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/visier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/visier/agentic-access/visier-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/visier-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/visier/terms/visier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/visier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/visier/privacy/visier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/visier-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/visier/deprecation/visier-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/visier-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/visier/compliance/visier-compliance.yml
  title: ''
  type: Attestations
  url: compliance/visier-compliance.yml
- group: other
  href: https://artifacts.apis.io/visier/eligibility/visier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/visier-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/visier/data-license/visier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/visier-data-license.yml
created: '2026-08-02'
description: Visier is a workforce and people analytics platform that consolidates HR, talent, compensation, and operational data into a purpose-built people data model, then exposes that model for analysis, planning, and AI-assisted question answering. Visier publishes a broad suite of public REST APIs — Data In (Direct Data Intake, Data Upload, job handling), Data Out (Data Query, Vee, exports), Administration (tenants, users, profiles, permissions, projects), Analytic Model (data model, concepts, metrics, dimensions), Planning, Webhooks, and dataset APIs such as Compensation Benchmarks and the Skills Intelligence Engine. OpenAPI v3 definitions for every collection are published on GitHub at visier/openapi-clients, generated Python SDKs ship to PyPI, and a hosted Visier Query MCP server exposes Vee and data-query tools to MCP clients over OAuth 2.0.
image: https://www.visier.com/static/visier-og-image-289b36a6392a307b7342ffcf69bdee4c.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at {vanity_name}.app.visier.com over HTTP; 11 tools listed.
  name: Visier Query MCP Server
  slug: visier-query-mcp-server
modified: '2026-10-06'
name: Visier
nav: Providers
network: true
overview: 'Visier publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including Analytic Objects V2 API, Benchmarks API, Concepts V2 API, and 48 more. Tagged areas include Company, People Analytics, Workforce Analytics, Human Resources, and HR Technology.


  The Visier catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Visier''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 40 more developer resources.'
random_paper: 8
rate_limits:
- limit_count: 2
  name: Visier Rate Limits
  slug: visier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Visier API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 18
  slug: visier-rules
scopes:
- name: Visier Scopes
  scope_count: 2
  slug: visier-scopes
  summary_line: 2 scopes · authorizationCode/password
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.55
      facet: regulatory
      mean: 18.8
      score: 49.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 61.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.59
  coverage:
    artifact_dirs: 41
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 53.8
    developer_ergonomics: 82.7
    discoverability: 78.6
    operational_transparency: 76.2
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 46.0
      total: 50
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 49.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/visier/visier-2026-08-17T082801.png
security:
- kind: authentication
  name: Visier Authentication
  slug: visier-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Visier Domain Security
  slug: visier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Visier Vulnerability Disclosure
  slug: visier-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Visier Trust Center
  slug: visier-trust-center
  summary_line: SOC 2, CSA STAR Level 1
skill_count: 7
skills:
- name: Ask Vee a natural-language workforce question
  slug: visier-ask-vee
- name: Authenticate against the Visier API
  slug: visier-authenticate
- name: Benchmark pay with Visier Compensation Benchmarks
  slug: visier-benchmark-compensation
- name: Load data into Visier with Direct Data Intake
  slug: visier-direct-data-intake
- name: Query workforce metrics from Visier
  slug: visier-query-workforce-metrics
- name: Extract and match skills with the Visier Skills Intelligence Engine
  slug: visier-skills-intelligence
- name: Subscribe to Visier platform events with webhooks
  slug: visier-subscribe-to-platform-events
slug: visier
tags:
- Company
- People Analytics
- Workforce Analytics
- Human Resources
- HR Technology
- Workforce Planning
- Analytics
- Business Intelligence
- Compensation
- Skills
- Artificial Intelligence
- MCP
website: https://www.visier.com/
---
