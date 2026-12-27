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
  trial: false
  try_now: false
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 153
  human_in_the_loop: 3
  name: Agco Agentic Access
  operation_count: 288
  slug: agco-agentic-access
  summary_line: 288 operations · 153 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.agcocorp.com
  baseurl_source: declared
  description: Access machine location and tracking data.
  name: agco Locations API
  slug: agco-locations-api
- baseURL: https://api.agcocorp.com
  baseurl_source: declared
  description: Access machine information and status.
  name: agco Machines API
  slug: agco-machines-api
- baseURL: https://api.agcocorp.com
  baseurl_source: declared
  description: Retrieve machine telemetry and sensor data.
  name: agco Telemetry API
  slug: agco-telemetry-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Activities API from Agco — 2 operation(s) for activities.
  name: Agco Activities API
  slug: agco-activities-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The ActivityRuns API from Agco — 3 operation(s) for activityruns.
  name: Agco Activity Runs API
  slug: agco-activityruns-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The AftermarketServices API from Agco — 6 operation(s) for aftermarketservices.
  name: Agco Aftermarket Services API
  slug: agco-aftermarketservices-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Agents API from Agco — 6 operation(s) for agents.
  name: Agco Agents API
  slug: agco-agents-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Authentication API from Agco — 9 operation(s) for authentication.
  name: Agco Authentication API
  slug: agco-authentication-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The AuthorizationCategories API from Agco — 4 operation(s) for authorizationcategories.
  name: Agco Authorization Categories API
  slug: agco-authorizationcategories-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The AuthorizationCodeDefinitions API from Agco — 3 operation(s) for authorizationcodedefinitions.
  name: Agco Authorization Code Definitions API
  slug: agco-authorizationcodedefinitions-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The AuthorizationCodes API from Agco — 4 operation(s) for authorizationcodes.
  name: Agco Authorization Codes API
  slug: agco-authorizationcodes-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The AuthorizationContactInformation API from Agco — 1 operation(s) for authorizationcontactinformation.
  name: Agco Authorization Contact Information API
  slug: agco-authorizationcontactinformation-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Brands API from Agco — 1 operation(s) for brands.
  name: Agco Brands API
  slug: agco-brands-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Bundles API from Agco — 2 operation(s) for bundles.
  name: Agco Bundles API
  slug: agco-bundles-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Clients API from Agco — 4 operation(s) for clients.
  name: Agco Clients API
  slug: agco-clients-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The ContentDefinitions API from Agco — 6 operation(s) for contentdefinitions.
  name: Agco Content Definitions API
  slug: agco-contentdefinitions-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The ContentRelease API from Agco — 2 operation(s) for contentrelease.
  name: Agco Content Release API
  slug: agco-contentrelease-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The ContentSubmissions API from Agco — 7 operation(s) for contentsubmissions.
  name: Agco Content Submissions API
  slug: agco-contentsubmissions-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The ContentSubmissionTypes API from Agco — 2 operation(s) for contentsubmissiontypes.
  name: Agco Content Submission Types API
  slug: agco-contentsubmissiontypes-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The DealerByCountry API from Agco — 1 operation(s) for dealerbycountry.
  name: Agco Dealer By Country API
  slug: agco-dealerbycountry-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Dealers API from Agco — 2 operation(s) for dealers.
  name: Agco Dealers API
  slug: agco-dealers-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Files API from Agco — 3 operation(s) for files.
  name: Agco Files API
  slug: agco-files-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The FileUploadIndexFields API from Agco — 1 operation(s) for fileuploadindexfields.
  name: Agco File Upload Index Fields API
  slug: agco-fileuploadindexfields-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The FileUploadTypes API from Agco — 1 operation(s) for fileuploadtypes.
  name: Agco File Upload Types API
  slug: agco-fileuploadtypes-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The GlobalImageCategories API from Agco — 2 operation(s) for globalimagecategories.
  name: Agco Global Image Categories API
  slug: agco-globalimagecategories-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The GlobalImages API from Agco — 3 operation(s) for globalimages.
  name: Agco Global Images API
  slug: agco-globalimages-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The JobRuns API from Agco — 2 operation(s) for jobruns.
  name: Agco Job Runs API
  slug: agco-jobruns-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Jobs API from Agco — 2 operation(s) for jobs.
  name: Agco Jobs API
  slug: agco-jobs-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Languages API from Agco — 2 operation(s) for languages.
  name: Agco Languages API
  slug: agco-languages-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The LicenseActivations API from Agco — 4 operation(s) for licenseactivations.
  name: Agco License Activations API
  slug: agco-licenseactivations-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Licenses API from Agco — 2 operation(s) for licenses.
  name: Agco Licenses API
  slug: agco-licenses-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Logs API from Agco — 2 operation(s) for logs.
  name: Agco Logs API
  slug: agco-logs-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Notifications API from Agco — 1 operation(s) for notifications.
  name: Agco Notifications API
  slug: agco-notifications-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The PackageReports API from Agco — 2 operation(s) for packagereports.
  name: Agco Package Reports API
  slug: agco-packagereports-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Packages API from Agco — 2 operation(s) for packages.
  name: Agco Packages API
  slug: agco-packages-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The PackageTypetoBundles API from Agco — 2 operation(s) for packagetypetobundles.
  name: Agco Package Typeto Bundles API
  slug: agco-packagetypetobundles-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Permissions API from Agco — 2 operation(s) for permissions.
  name: Agco Permissions API
  slug: agco-permissions-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The PriorityPackages API from Agco — 2 operation(s) for prioritypackages.
  name: Agco Priority Packages API
  slug: agco-prioritypackages-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Release API from Agco — 4 operation(s) for release.
  name: Agco Release API
  slug: agco-release-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Reporting API from Agco — 10 operation(s) for reporting.
  name: Agco Reporting API
  slug: agco-reporting-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Roles API from Agco — 3 operation(s) for roles.
  name: Agco Roles API
  slug: agco-roles-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Steps API from Agco — 2 operation(s) for steps.
  name: Agco Steps API
  slug: agco-steps-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The StringDefinitions API from Agco — 3 operation(s) for stringdefinitions.
  name: Agco String Definitions API
  slug: agco-stringdefinitions-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The StringTranslations API from Agco — 3 operation(s) for stringtranslations.
  name: Agco String Translations API
  slug: agco-stringtranslations-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The TranslationKeys API from Agco — 2 operation(s) for translationkeys.
  name: Agco Translation Keys API
  slug: agco-translationkeys-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The TranslationRequests API from Agco — 3 operation(s) for translationrequests.
  name: Agco Translation Requests API
  slug: agco-translationrequests-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The TranslationSets API from Agco — 9 operation(s) for translationsets.
  name: Agco Translation Sets API
  slug: agco-translationsets-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The UpdateGroupClientRelationships API from Agco — 2 operation(s) for updategroupclientrelationships.
  name: Agco Update Group Client Relationships API
  slug: agco-updategroupclientrelationships-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The UpdateGroups API from Agco — 3 operation(s) for updategroups.
  name: Agco Update Groups API
  slug: agco-updategroups-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The UpdateGroupSubscriptions API from Agco — 3 operation(s) for updategroupsubscriptions.
  name: Agco Update Group Subscriptions API
  slug: agco-updategroupsubscriptions-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The UpdateSystem API from Agco — 2 operation(s) for updatesystem.
  name: Agco Update System API
  slug: agco-updatesystem-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The UserContentDefinitions API from Agco — 2 operation(s) for usercontentdefinitions.
  name: Agco User Content Definitions API
  slug: agco-usercontentdefinitions-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Users API from Agco — 3 operation(s) for users.
  name: Agco Users API
  slug: agco-users-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The VoucherHistory API from Agco — 1 operation(s) for voucherhistory.
  name: Agco Voucher History API
  slug: agco-voucherhistory-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Vouchers API from Agco — 3 operation(s) for vouchers.
  name: Agco Vouchers API
  slug: agco-vouchers-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The File Uploads API from Agco — 1 operation(s) for file uploads.
  name: Agco File Uploads API
  slug: agco-file-uploads-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The Package Types API from Agco — 3 operation(s) for package types.
  name: Agco Package Types API
  slug: agco-package-types-api
- baseURL: https://secure.agco-ats.com
  baseurl_source: contract
  description: The User Permissions API from Agco — 5 operation(s) for user permissions.
  name: Agco User Permissions API
  slug: agco-user-permissions-api
artifact_total: 96
collections:
- collection_type: open
  name: AGCO AgCommand API
  slug: open-agco-agcommand-api
- collection_type: open
  name: AGCO AgCommand Locations API
  slug: open-agco-locations-api
- collection_type: open
  name: AGCO AgCommand Locations Machines API
  slug: open-agco-machines-api
- collection_type: open
  name: AGCO AgCommand Locations Telemetry API
  slug: open-agco-telemetry-api
common:
- group: commercial
  href: https://artifacts.apis.io/agco/finops/agco-finops.yml
  title: ''
  type: FinOps
  url: finops/agco-finops.yml
- group: other
  href: https://artifacts.apis.io/agco/capabilities/agco-capability-edges.yml
  title: agco Business Capability Map
  type: CapabilityMap
  url: capabilities/agco-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agco/agentic-access/agco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agco/security/agco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agco/authentication/agco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agco-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agco-corporation
- group: start
  title: ''
  type: Portal
  url: https://get.agcoconnect.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/agco/agco-json-api-profiles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agco
- group: company
  title: ''
  type: Blog
  url: https://news.agcocorp.com/
- group: docs
  href: https://artifacts.apis.io/agco/json-schema/agco-location-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/agco-location-schema.json
- group: docs
  href: https://artifacts.apis.io/agco/json-schema/agco-machine-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/agco-machine-schema.json
- group: docs
  href: https://artifacts.apis.io/agco/json-schema/agco-telemetry-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/agco-telemetry-schema.json
- group: design
  href: https://artifacts.apis.io/agco/json-structure/agco-location-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/agco-location-structure.json
- group: design
  href: https://artifacts.apis.io/agco/json-structure/agco-machine-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/agco-machine-structure.json
- group: design
  href: https://artifacts.apis.io/agco/json-structure/agco-telemetry-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/agco-telemetry-structure.json
- group: design
  href: https://artifacts.apis.io/agco/json-ld/agco-telematics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agco-telematics-context.jsonld
- group: build
  href: https://artifacts.apis.io/agco/examples/agco-location-example.json
  title: ''
  type: Examples
  url: examples/agco-location-example.json
- group: build
  href: https://artifacts.apis.io/agco/examples/agco-machine-example.json
  title: ''
  type: Examples
  url: examples/agco-machine-example.json
- group: build
  href: https://artifacts.apis.io/agco/examples/agco-telemetry-example.json
  title: ''
  type: Examples
  url: examples/agco-telemetry-example.json
- group: design
  href: https://artifacts.apis.io/agco/rules/agco-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/agco-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agco/vocabulary/agco-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/agco-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/agco/packages/agco-packages.yml
  title: ''
  type: Packages
  url: packages/agco-packages.yml
- group: agent
  href: https://artifacts.apis.io/agco/mcp/agco-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/agco-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agco/llms/agco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agco-llms.txt
- group: design
  href: https://artifacts.apis.io/agco/conformance/agco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agco-conformance.yml
- group: design
  href: https://artifacts.apis.io/agco/errors/agco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agco/lifecycle/agco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agco/conventions/agco-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agco-conventions.yml
- group: design
  href: https://artifacts.apis.io/agco/data-model/agco-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agco-data-model.yml
- group: other
  href: https://artifacts.apis.io/agco/overlays/agco-ats-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agco-ats-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/agco/plans/agco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agco/rate-limits/agco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agco-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://secure.agco-ats.com/swagger
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/agco/agco-json-api-profiles
- group: operate
  title: ''
  type: Support
  url: https://agcocorp.support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agcocorp.com/us/en/home/compliance-center/privacy-statement/privacy-statement-en.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agcocorp.com/us/en/home/compliance-center/legal.html
- group: start
  title: ''
  type: Login
  url: https://access.agcocorp.com/en/
- group: company
  title: ''
  type: Website
  url: https://www.agcocorp.com/
- group: commercial
  href: https://artifacts.apis.io/agco/terms/agco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agco/privacy/agco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agco/eligibility/agco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agco/ai-preferences/agco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agco/data-license/agco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agco-data-license.yml
created: '2026-05-04'
description: 'AGCO is a global manufacturer of agricultural machinery and precision-ag technology — Fendt, Massey Ferguson, Valtra, Challenger, GSI and PTx. Its one publicly reachable machine-readable contract is the AGCO Technical Support (ATS) API at secure.agco-ats.com: a Swagger 2.0 document with 285 operations across 55 tags, served with a public Swagger UI, covering dealer records, authorization codes and vouchers, software package distribution to Electronic Diagnostic Tool (EDT) installations, a content submission and release pipeline, translation workflow, and AGCO Power aftermarket services. AGCO also publishes three first-party JSON:API profiles standardising filtering, search and change events. The AgCommand telematics API announced in 2015 for third-party developers has no reachable public documentation: the developer portal at developer.agcocorp.com no longer publishes and api.agcocorp.com is an API Gateway that authenticates every path.'
examples:
- key_count: 7
  name: Agco Location Example
  slug: agco-location-example
- key_count: 11
  name: Agco Machine Example
  slug: agco-machine-example
- key_count: 11
  name: Agco Telemetry Example
  slug: agco-telemetry-example
features:
- description: Real-time access to machine performance data including engine speed, load, fuel consumption, and fault codes from AGCO Connect-ready equipment.
  name: Machine Telematics
- description: GPS-based machine location history enabling field work tracking and fleet management dashboards.
  name: Fleet Location Tracking
- description: Remote access to machine diagnostic codes enabling proactive maintenance and reducing downtime.
  name: Diagnostic Fault Codes
- description: Standardized filtering, search, and change event profiles for consistent API behavior across all resources.
  name: JSON API Profiles
- description: Single API access to data from Fendt, Massey Ferguson, Challenger, and Valtra agricultural equipment.
  name: Multi-Brand Coverage
finops:
- has_sources: true
  method: derived
  name: Agco Finops
  primary_unit: ''
  service_category: ''
  slug: agco-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agco.png
integrations:
- description: Integration of AGCO telematics data with Procore construction and project management workflows.
  name: Procore
- description: Integration with precision agriculture software platforms for combined field and machine data analysis.
  name: Precision Ag Software
json_schemas:
- name: MachineLocation
  property_count: 7
  slug: agco-location
- name: Machine
  property_count: 11
  slug: agco-machine
- name: Telemetry
  property_count: 11
  slug: agco-telemetry
json_structures:
- name: Agco Location Structure
  property_count: 7
  slug: agco-location-structure
- name: Agco Machine Structure
  property_count: 11
  slug: agco-machine-structure
- name: Agco Telemetry Structure
  property_count: 11
  slug: agco-telemetry-structure
jsonld:
- class_count: 3
  name: Agco Telematics Context
  property_count: 24
  slug: agco-telematics-context
layout: provider
modified: '2026-09-04'
name: Agco
nav: Providers
network: true
overview: 'Agco publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Locations API, Machines API, Telemetry API, and 55 more. Tagged areas include Fortune 500, Agriculture, Farm Equipment, Manufacturing, and Telematics.


  The Agco catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Agco''s developer surface includes authentication, developer portal, getting-started guide, engineering blog, code examples, API reference, documentation, and 39 more developer resources.'
plans:
- name: Agco Plans Pricing
  plan_count: 0
  slug: agco-plans-pricing
press:
- date: ''
  title: AGCO Tech Day 2025 is coming next week! We're ...
  url: https://www.facebook.com/AGCOcorp/posts/agco-tech-day-2025-is-coming-next-weekwere-showcasing-the-latest-in-ai-autonomy-/1252586473563773/
- date: ''
  title: 'Press release: AI- and sensor solution awarded silver ...'
  url: https://www.linkedin.com/pulse/press-release-ai-sensor-solution-awarded-silver-medal-agritechnica-z9tdf
- date: ''
  title: AGCO Tech Day 2025 Spotlights AI, Autonomy and Mixed ...
  url: https://investors.agcocorp.com/news-releases/news-release-details/agco-tech-day-2025-spotlights-ai-autonomy-and-mixed-fleet
- date: ''
  title: AGCO Invests in AI-Weeding Company
  url: https://www.no-tillfarmer.com/articles/11047-agco-invests-in-ai-weeding-company
- date: ''
  title: AGCO to Showcase Full-Line Innovation and Smart ...
  url: https://www.prnewswire.com/news-releases/agco-to-showcase-full-line-innovation-and-smart-farming-technologies-at-agritechnica-2025-302604586.html
random_paper: 10
rate_limits:
- limit_count: 0
  name: Agco Rate Limits
  slug: agco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Agco — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: agco-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Agco API Rules
  rule_count: 25
  severity_counts:
    error: 14
    hint: 0
    info: 0
    warn: 11
  slug: agco-spectral-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.48
  coverage:
    artifact_dirs: 43
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 45.5
    contract_quality: 67.4
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.8
      total: 58
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agco/agco-2026-06-20T165808.png
security:
- kind: authentication
  name: Agco Ats Authentication
  slug: agco-ats-authentication
  summary_line: 0 schemes
- kind: authentication
  name: Agco Authentication
  slug: agco-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Agco Domain Security
  slug: agco-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: Audit an EDT client's update subscriptions
  slug: agco-audit-client-update-subscriptions
  url: https://artifacts.apis.io/agco/skills/agco-audit-client-update-subscriptions.md
- name: Look up an AGCO dealer
  slug: agco-look-up-a-dealer
  url: https://artifacts.apis.io/agco/skills/agco-look-up-a-dealer.md
- name: Look up AGCO Power engine and ECU data
  slug: agco-look-up-agco-power-engine-data
  url: https://artifacts.apis.io/agco/skills/agco-look-up-agco-power-engine-data.md
slug: agco
tags:
- Fortune 500
- Agriculture
- Farm Equipment
- Manufacturing
- Telematics
- Precision Agriculture
use_cases:
- description: Build web and mobile dashboards that display real-time machine location, performance, and fuel status for farm operators.
  name: Farm Management Dashboard
- description: Monitor machine fault codes and engine hours remotely to schedule preventive maintenance before failures occur.
  name: Predictive Maintenance
- description: Track machine location and activity data to document field operations, coverage areas, and productivity metrics.
  name: Field Work Tracking
- description: Monitor fuel levels and consumption rates across a fleet to optimize refueling logistics and reduce costs.
  name: Fuel Management
- description: Integrate AGCO machine data into existing farm management or precision agriculture software platforms.
  name: Telematics Integration
website: https://www.agcocorp.com/
---
