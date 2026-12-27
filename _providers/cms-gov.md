---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: CMS — Centers for Medicare & Medicaid Services Agentic Access
  operation_count: 155
  slug: cms-gov-agentic-access
  summary_line: 155 operations · 26 acting · 1 human-in-the-loop
api_count: 39
apis:
- baseURL: https://www.cms.gov/medicare-coverage-database/api
  baseurl_source: contract
  description: The Articles API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for articles.
  name: CMS — Centers for Medicare & Medicaid Services Articles API
  slug: cms-gov-articles-api
- baseURL: https://qpp.cms.gov/api
  baseurl_source: contract
  description: The Benchmarks API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for benchmarks.
  name: CMS — Centers for Medicare & Medicaid Services Benchmarks API
  slug: cms-gov-benchmarks-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: The Drugs API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for drugs.
  name: CMS — Centers for Medicare & Medicaid Services Drugs API
  slug: cms-gov-drugs-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: The Eligibility API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for eligibility.
  name: CMS — Centers for Medicare & Medicaid Services Eligibility API
  slug: cms-gov-eligibility-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: The Issuers API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for issuers.
  name: CMS — Centers for Medicare & Medicaid Services Issuers API
  slug: cms-gov-issuers-api
- baseURL: https://www.cms.gov/medicare-coverage-database/api
  baseurl_source: contract
  description: The LCD API from CMS — Centers for Medicare & Medicaid Services — 2 operation(s) for lcd.
  name: CMS — Centers for Medicare & Medicaid Services LCD API
  slug: cms-gov-lcd-api
- baseURL: https://qpp.cms.gov/api
  baseurl_source: contract
  description: The Measurements API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for measurements.
  name: CMS — Centers for Medicare & Medicaid Services Measurements API
  slug: cms-gov-measurements-api
- baseURL: https://www.cms.gov/medicare-coverage-database/api
  baseurl_source: contract
  description: The MEDCAC API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for medcac.
  name: CMS — Centers for Medicare & Medicaid Services MEDCAC API
  slug: cms-gov-medcac-api
- baseURL: https://www.cms.gov/medicare-coverage-database/api
  baseurl_source: contract
  description: The NCD API from CMS — Centers for Medicare & Medicaid Services — 2 operation(s) for ncd.
  name: CMS — Centers for Medicare & Medicaid Services NCD API
  slug: cms-gov-ncd-api
- baseURL: https://api.dpc.cms.gov/api/v1
  baseurl_source: contract
  description: The Organization API from CMS — Centers for Medicare & Medicaid Services — 2 operation(s) for organization.
  name: CMS — Centers for Medicare & Medicaid Services Organization API
  slug: cms-gov-organization-api
- baseURL: https://api.dpc.cms.gov/api/v1
  baseurl_source: contract
  description: The Practitioner API from CMS — Centers for Medicare & Medicaid Services — 2 operation(s) for practitioner.
  name: CMS — Centers for Medicare & Medicaid Services Practitioner API
  slug: cms-gov-practitioner-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: The Providers API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for providers.
  name: CMS — Centers for Medicare & Medicaid Services Providers API
  slug: cms-gov-providers-api
- baseURL: https://qpp.cms.gov/api
  baseurl_source: contract
  description: The Scoring API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for scoring.
  name: CMS — Centers for Medicare & Medicaid Services Scoring API
  slug: cms-gov-scoring-api
- baseURL: https://qpp.cms.gov/api
  baseurl_source: contract
  description: The Submissions API from CMS — Centers for Medicare & Medicaid Services — 2 operation(s) for submissions.
  name: CMS — Centers for Medicare & Medicaid Services Submissions API
  slug: cms-gov-submissions-api
- description: Provides Original Medicare claims data to fee-for-service Medicare providers in a structured, standardized FHIR format at the point of care. Helps providers gain complete views of patient medical hist
  name: CMS Data at the Point of Care (DPC) API
  slug: cms-data-at-the-point-of-care-dpc-api
- description: The API behind Finder.Healthcare.gov that helps users find private health plans available outside the Health Insurance Marketplace. Supports individual plan lookups, small group plan searches, and geo
  name: CMS Finder API
  slug: cms-finder-api
- description: Enables QPP participants to submit quality performance data and receive real-time performance scoring feedback. Supports Merit-based Incentive Payment System (MIPS) and Advanced Alternative Payment Mo
  name: CMS Quality Payment Program (QPP) Submissions API
  slug: cms-quality-payment-program-qpp-submissions-api
- description: data.cms.gov hosts hundreds of CMS datasets including Medicare Fee-for-Service utilization and payment data, Provider of Services files, Medicare Part B/D Prescriber summaries, Marketplace open enroll
  name: CMS Socrata Open Data API (data.cms.gov)
  slug: cms-socrata-open-data
- description: The Provider Data Catalog API (formerly Hospital Compare) exposes the Medicare.gov Care Compare datasets including Hospital, Nursing Home, Home Health, Hospice, Physician, Long-Term Care Hospital, Inp
  name: CMS Provider Data Catalog API (Care Compare)
  slug: cms-provider-data-catalog
- description: The NPPES NPI Registry API provides free public access to look up active National Provider Identifier records for individual and organizational healthcare providers, supporting FHIR-compatible JSON re
  name: NPPES NPI Registry API
  slug: nppes-npi-registry
- description: The Healthcare.gov Marketplace API and accompanying Open Data Plan Finder exposes Qualified Health Plan (QHP) details, plan attributes, provider networks, and formularies for the Federally-Facilitated
  name: Healthcare.gov Marketplace API
  slug: healthcare-gov-marketplace
- description: The Quality Payment Program Measures Data repository and REST API publish machine-readable specifications of MIPS quality, promoting interoperability, improvement activities, and cost measures for eac
  name: CMS Quality Payment Program (QPP) Measures API
  slug: qpp-measures-api
- description: The Medicare Coverage Database publishes National Coverage Determinations (NCDs), Local Coverage Determinations (LCDs), articles, and coding guidance used to determine Medicare coverage and reimbursem
  name: Medicare Coverage Database (MCD) API
  slug: medicare-coverage-database
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: API through which an authenticated and authorized PDP sponsor may request a bulk-data export from a server.
  name: CMS — Centers for Medicare & Medicaid Services 1. Export API
  slug: cms-gov-1-export-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: API to determine the status of the job, the files to download once the job is complete and an endpoint to cancel a job
  name: CMS — Centers for Medicare & Medicaid Services 2. Status API
  slug: cms-gov-2-status-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: After creating a job, the API to download the generated bulk download files
  name: CMS — Centers for Medicare & Medicaid Services 3. Download API
  slug: cms-gov-3-download-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: Provide the standard required FHIR capability statement
  name: CMS — Centers for Medicare & Medicaid Services 4. Capabilities API
  slug: cms-gov-4-capabilities-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: The admin-api API from CMS — Centers for Medicare & Medicaid Services — 5 operation(s) for admin-api.
  name: CMS — Centers for Medicare & Medicaid Services Admin API
  slug: cms-gov-admin-api-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: Information about the state of Marketplace API.
  name: CMS — Centers for Medicare & Medicaid Services API Reference API
  slug: cms-gov-api-reference-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: The Attribution API from CMS — Centers for Medicare & Medicaid Services — 2 operation(s) for attribution.
  name: CMS — Centers for Medicare & Medicaid Services Attribution API
  slug: cms-gov-attribution-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: Information about the bulk data json files maintained by Marketplace API.
  name: CMS — Centers for Medicare & Medicaid Services Bulk Data API
  slug: cms-gov-bulk-data-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: Provide the standard required FHIR capability statement
  name: CMS — Centers for Medicare & Medicaid Services Capabilities API
  slug: cms-gov-capabilities-api
- baseURL: https://www.medicare.gov/api/procedure-price-lookup/api/v1/core
  baseurl_source: contract
  description: Search CPT/HCPCS codes by procedure codes or terms describing medical procedures. Get code details for a given procedure code.
  name: CMS — Centers for Medicare & Medicaid Services Code Search API
  slug: cms-gov-code-search-api
- baseURL: https://www.medicare.gov/api/procedure-price-lookup/api/v1/core
  baseurl_source: contract
  description: For a given procedure code or entire set of codes, get national averages for the amount Medicare pays hospitals or surgical centers, and the national average copay amounts.
  name: CMS — Centers for Medicare & Medicaid Services Cost Search API
  slug: cms-gov-cost-search-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: After creating a job, the API to download the generated bulk download files
  name: CMS — Centers for Medicare & Medicaid Services Download API
  slug: cms-gov-download-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: Enrollment grouping validation and information.
  name: CMS — Centers for Medicare & Medicaid Services Enrollments API
  slug: cms-gov-enrollments-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: API through which an authenticated and authorized PDP sponsor may request a bulk-data export from a server.
  name: CMS — Centers for Medicare & Medicaid Services Export API
  slug: cms-gov-export-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: The health-api API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for health-api.
  name: CMS — Centers for Medicare & Medicaid Services Health API
  slug: cms-gov-health-api-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: Household specific calculations, including eligibility information, out of pocket costs, poverty levels, and cost benchmarks.
  name: CMS — Centers for Medicare & Medicaid Services Households & Eligibility API
  slug: cms-gov-households-eligibility-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: Data related to health insurance issuers on the marketplace.
  name: CMS — Centers for Medicare & Medicaid Services Insurance Issuers API
  slug: cms-gov-insurance-issuers-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: Data on both health and dental insurance plans.
  name: CMS — Centers for Medicare & Medicaid Services Insurance Plans API
  slug: cms-gov-insurance-plans-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: The Job API from CMS — Centers for Medicare & Medicaid Services — 4 operation(s) for job.
  name: CMS — Centers for Medicare & Medicaid Services Job API
  slug: cms-gov-job-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: The maintenance-mode-api API from CMS — Centers for Medicare & Medicaid Services — 1 operation(s) for maintenance-mode-api.
  name: CMS — Centers for Medicare & Medicaid Services Maintenance Mode API
  slug: cms-gov-maintenance-mode-api-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: contract
  description: Lookup information on providers, drugs, and what is covered under what plans.
  name: CMS — Centers for Medicare & Medicaid Services Provider & Drug Coverage API
  slug: cms-gov-provider-drug-coverage-api
- baseURL: https://api.bluebutton.cms.gov/v2/fhir
  baseurl_source: declared
  description: API to determine the status of the job, the files to download once the job is complete and an endpoint to cancel a job
  name: CMS — Centers for Medicare & Medicaid Services Status API
  slug: cms-gov-status-api
- baseURL: https://www.cms.gov/medicare-coverage-database/api
  baseurl_source: declared
  description: The Auth API from CMS — Centers for Medicare & Medicaid Services — 5 operation(s) for auth.
  name: CMS — Centers for Medicare & Medicaid Services Auth API
  slug: cms-gov-auth-api
- baseURL: https://api.ab2d.cms.gov/api/v2
  baseurl_source: declared
  description: The Bulk Export API from CMS — Centers for Medicare & Medicaid Services — 10 operation(s) for bulk export.
  name: CMS — Centers for Medicare & Medicaid Services Bulk Export API
  slug: cms-gov-bulk-export-api
- baseURL: https://data.cms.gov/data-api/v1
  baseurl_source: declared
  description: The Catalog API from CMS — Centers for Medicare & Medicaid Services — 4 operation(s) for catalog.
  name: CMS — Centers for Medicare & Medicaid Services Catalog API
  slug: cms-gov-catalog-api
- baseURL: https://prod.bfd.cms.gov/v2/fhir
  baseurl_source: declared
  description: The Coverage API from CMS — Centers for Medicare & Medicaid Services — 2 operation(s) for coverage.
  name: CMS — Centers for Medicare & Medicaid Services Coverage API
  slug: cms-gov-coverage-api
- baseURL: https://www.cms.gov/medicare-coverage-database/api
  baseurl_source: declared
  description: The Data API from CMS — Centers for Medicare & Medicaid Services — 5 operation(s) for data.
  name: CMS — Centers for Medicare & Medicaid Services Data API
  slug: cms-gov-data-api
- baseURL: https://prod.bfd.cms.gov/v2/fhir
  baseurl_source: declared
  description: The ExplanationOfBenefit API from CMS — Centers for Medicare & Medicaid Services — 2 operation(s) for explanationofbenefit.
  name: CMS — Centers for Medicare & Medicaid Services Explanation Of Benefit API
  slug: cms-gov-explanationofbenefit-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: declared
  description: Geographic data, including information on states, counties, and zipcodes.
  name: CMS — Centers for Medicare & Medicaid Services Geography API
  slug: cms-gov-geography-api
- baseURL: https://www.cms.gov/medicare-coverage-database/api
  baseurl_source: declared
  description: The Group API from CMS — Centers for Medicare & Medicaid Services — 4 operation(s) for group.
  name: CMS — Centers for Medicare & Medicaid Services Group API
  slug: cms-gov-group-api
- baseURL: https://www.cms.gov/medicare-coverage-database/api
  baseurl_source: declared
  description: The Metadata API from CMS — Centers for Medicare & Medicaid Services — 5 operation(s) for metadata.
  name: CMS — Centers for Medicare & Medicaid Services Metadata API
  slug: cms-gov-metadata-api
- baseURL: https://prod.bfd.cms.gov/v2/fhir
  baseurl_source: declared
  description: The Patient API from CMS — Centers for Medicare & Medicaid Services — 4 operation(s) for patient.
  name: CMS — Centers for Medicare & Medicaid Services Patient API
  slug: cms-gov-patient-api
- baseURL: https://marketplace.api.healthcare.gov/api/v1
  baseurl_source: declared
  description: The Plans API from CMS — Centers for Medicare & Medicaid Services — 3 operation(s) for plans.
  name: CMS — Centers for Medicare & Medicaid Services Plans API
  slug: cms-gov-plans-api
artifact_total: 146
collections:
- collection_type: open
  name: CMS AB2D API
  slug: open-cms-gov-ab2d
- collection_type: open
  name: CMS AB2D Articles API
  slug: open-cms-gov-articles-api
- collection_type: open
  name: CMS AB2D Articles Auth API
  slug: open-cms-gov-auth-api
- collection_type: open
  name: CMS Beneficiary Claims Data API (BCDA)
  slug: open-cms-gov-bcda
- collection_type: open
  name: CMS AB2D Articles Benchmarks API
  slug: open-cms-gov-benchmarks-api
- collection_type: open
  name: CMS Beneficiary FHIR Data Server (BFD)
  slug: open-cms-gov-bfd
- collection_type: open
  name: CMS Blue Button 2.0 API
  slug: open-cms-gov-blue-button-2
- collection_type: open
  name: CMS AB2D Articles Bulk Export API
  slug: open-cms-gov-bulk-export-api
- collection_type: open
  name: CMS AB2D Articles Catalog API
  slug: open-cms-gov-catalog-api
- collection_type: open
  name: CMS AB2D Articles Coverage API
  slug: open-cms-gov-coverage-api
- collection_type: open
  name: CMS AB2D Articles Data API
  slug: open-cms-gov-data-api
- collection_type: open
  name: CMS Data at the Point of Care API (DPC)
  slug: open-cms-gov-dpc
- collection_type: open
  name: CMS AB2D Articles Drugs API
  slug: open-cms-gov-drugs-api
- collection_type: open
  name: CMS AB2D Articles Eligibility API
  slug: open-cms-gov-eligibility-api
- collection_type: open
  name: CMS AB2D Articles ExplanationOfBenefit API
  slug: open-cms-gov-explanationofbenefit-api
- collection_type: open
  name: CMS AB2D Articles Geography API
  slug: open-cms-gov-geography-api
- collection_type: open
  name: CMS AB2D Articles Group API
  slug: open-cms-gov-group-api
- collection_type: open
  name: CMS AB2D Articles Issuers API
  slug: open-cms-gov-issuers-api
- collection_type: open
  name: CMS AB2D Articles LCD API
  slug: open-cms-gov-lcd-api
- collection_type: open
  name: CMS Marketplace API
  slug: open-cms-gov-marketplace
- collection_type: open
  name: CMS Medicare Coverage Database API
  slug: open-cms-gov-mcd
- collection_type: open
  name: CMS AB2D Articles Measurements API
  slug: open-cms-gov-measurements-api
- collection_type: open
  name: CMS AB2D Articles MEDCAC API
  slug: open-cms-gov-medcac-api
- collection_type: open
  name: CMS AB2D Articles Metadata API
  slug: open-cms-gov-metadata-api
- collection_type: open
  name: CMS AB2D Articles NCD API
  slug: open-cms-gov-ncd-api
- collection_type: open
  name: CMS Open Data API (data.cms.gov)
  slug: open-cms-gov-open-data
- collection_type: open
  name: CMS AB2D Articles Organization API
  slug: open-cms-gov-organization-api
- collection_type: open
  name: CMS AB2D Articles Patient API
  slug: open-cms-gov-patient-api
- collection_type: open
  name: CMS AB2D Articles Plans API
  slug: open-cms-gov-plans-api
- collection_type: open
  name: CMS AB2D Articles Practitioner API
  slug: open-cms-gov-practitioner-api
- collection_type: open
  name: CMS Provider Data Catalog API
  slug: open-cms-gov-provider-data
- collection_type: open
  name: CMS AB2D Articles Providers API
  slug: open-cms-gov-providers-api
- collection_type: open
  name: CMS Quality Payment Program API
  slug: open-cms-gov-qpp
- collection_type: open
  name: CMS AB2D Articles Scoring API
  slug: open-cms-gov-scoring-api
- collection_type: open
  name: CMS AB2D Articles Submissions API
  slug: open-cms-gov-submissions-api
common:
- group: design
  href: https://artifacts.apis.io/cms-gov/rules/cms-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/cms-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/cms-gov/rules/cms-gov-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/cms-gov-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/cms-gov/vocabulary/cms-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cms-gov-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cms-gov/data-model/cms-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cms-gov-data-model.yml
- group: design
  href: https://artifacts.apis.io/cms-gov/errors/cms-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cms-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cms-gov/conformance/cms-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cms-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/cms-gov/overlays/cms-gov-code-search-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cms-gov-code-search-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cms-gov/well-known/cms-gov-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cms-gov-well-known.yml
- group: other
  href: https://artifacts.apis.io/cms-gov/hosts/cms-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cms-gov-hosts.yml
- group: build
  href: https://artifacts.apis.io/cms-gov/integrations/cms-gov-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cms-gov-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cms-gov/vendors/cms-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cms-gov-vendors.yml
- group: build
  href: https://artifacts.apis.io/cms-gov/packages/cms-gov-packages.yml
  title: ''
  type: SDKs
  url: packages/cms-gov-packages.yml
- group: build
  href: https://artifacts.apis.io/cms-gov/packages/cms-gov-packages.yml
  title: ''
  type: Packages
  url: packages/cms-gov-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cms.gov/medicare/medicaid-coordination/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.cms.gov/about-cms/contact/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cmsgov
- group: operate
  href: https://artifacts.apis.io/cms-gov/rate-limits/cms-gov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cms-gov-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.cms.gov/
- group: other
  href: https://artifacts.apis.io/cms-gov/capabilities/cms-gov-capability-edges.yml
  title: CMS — Centers for Medicare & Medicaid Services Business Capability Map
  type: CapabilityMap
  url: capabilities/cms-gov-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/CMSgov/beneficiary-fhir-data/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/CMSgov/beneficiary-fhir-data/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/CMSgov/beneficiary-fhir-data/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/CMSgov/beneficiary-fhir-data/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/CMSgov/beneficiary-fhir-data/blob/master/CONTRIBUTING.md
- group: commercial
  title: CC0-1.0
  type: License
  url: https://github.com/CMSgov/beneficiary-fhir-data/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/cms-gov/agentic-access/cms-gov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cms-gov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cms-gov/security/cms-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cms-gov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cms-gov/authentication/cms-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cms-gov-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cms-gov/scopes/cms-gov-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cms-gov-scopes.yml
- group: start
  title: CMS Homepage
  type: Portal
  url: https://www.cms.gov/
- group: start
  title: CMS Developer Hub
  type: Portal
  url: https://developer.cms.gov/
- group: build
  title: CMSgov GitHub Org
  type: SourceCode
  url: https://github.com/CMSgov
- group: operate
  title: Blue Button Developer Help
  type: Support
  url: https://github.com/CMSgov/bluebutton-developer-help
- group: operate
  title: Blue Button Google Group
  type: Forums
  url: https://groups.google.com/g/developer-group-for-cms-blue-button-api
- group: operate
  title: BCDA Google Group
  type: Forums
  url: https://groups.google.com/g/cms-bcda-api
- group: operate
  title: AB2D Google Group
  type: Forums
  url: https://groups.google.com/g/cms-ab2d-api
- group: operate
  title: DPC Support
  type: Support
  url: https://dpc.cms.gov/contact
- group: start
  title: Blue Button Sandbox
  type: Sandbox
  url: https://bluebutton.cms.gov/developers/#try-the-api
- group: start
  title: BCDA Sandbox
  type: Sandbox
  url: https://sandbox.bcda.cms.gov/
- group: start
  title: AB2D Sandbox
  type: Sandbox
  url: https://sandbox.ab2d.cms.gov/
- group: start
  title: DPC Sandbox
  type: Sandbox
  url: https://sandbox.dpc.cms.gov/
- group: auth
  title: Blue Button Authentication
  type: Authentication
  url: https://bluebutton.cms.gov/developers/#authorization
- group: auth
  title: BCDA Authentication
  type: Authentication
  url: https://bcda.cms.gov/guide.html#authentication
- group: operate
  title: Contact CMS
  type: Support
  url: https://www.cms.gov/about-cms/contact-current/contact-us
- group: company
  title: CMS Newsroom
  type: Blog
  url: https://www.cms.gov/newsroom
- group: commercial
  title: Privacy Policy
  type: Privacy
  url: https://www.cms.gov/about-cms/web-policies-important-links/privacy-policy
- group: docs
  title: CCIIO Regulations and Guidance
  type: Documentation
  url: https://www.cms.gov/cclio/regulations-and-guidance
- group: docs
  title: Argonaut FHIR Implementation Guide
  type: Documentation
  url: https://confluence.hl7.org/display/FHIR/Argonaut+Implementation+Guide+Home+Page
- group: docs
  title: CARIN Blue Button FHIR IG
  type: Documentation
  url: https://hl7.org/fhir/us/carin-bb/
- group: docs
  title: HL7 FHIR Bulk Data Access IG
  type: Documentation
  url: https://hl7.org/fhir/uv/bulkdata/
- group: company
  title: About CMS
  type: About
  url: https://www.cms.gov/about-cms
- group: other
  title: CMS RSS Feeds
  type: Feeds
  url: https://www.cms.gov/about-cms/contact-current/cms-rss-feeds
- group: operate
  href: https://artifacts.apis.io/cms-gov/deprecation/cms-gov-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/cms-gov-deprecation-policy.yml
coverage:
  checked: '2026-12-08'
  detail: OpenAPI files at https://api.bluebutton.cms.gov/openapi.json and https://api.ab2d.cms.gov/openapi.json returned 404 or timed out, indicating no published spec.
  evidence:
  - status: 404
    url: https://api.bluebutton.cms.gov/openapi.json
  - status: timeout
    url: https://api.ab2d.cms.gov/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: The Centers for Medicare & Medicaid Services (CMS) is the U.S. federal agency within the Department of Health and Human Services that administers Medicare, Medicaid, the Children's Health Insurance Program (CHIP), the Health Insurance Marketplace, and the broader CMS open-data program. CMS operates one of the largest collections of HL7 FHIR APIs in the U.S. federal government — Blue Button 2.0, BCDA, AB2D, DPC, and the upstream BFD server — alongside the Marketplace API, the data.cms.gov open-data catalog, the Provider Data Catalog, the Quality Payment Program API, and the Medicare Coverage Database.
examples:
- key_count: 5
  name: CMS — Centers for Medicare & Medicaid Services Bcda Job Example
  slug: cms-gov-bcda-job-example
- key_count: 16
  name: CMS — Centers for Medicare & Medicaid Services Explanation Of Benefit Example
  slug: cms-gov-explanation-of-benefit-example
- key_count: 14
  name: CMS — Centers for Medicare & Medicaid Services Marketplace Plan Example
  slug: cms-gov-marketplace-plan-example
- key_count: 8
  name: CMS — Centers for Medicare & Medicaid Services Patient Example
  slug: cms-gov-patient-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cms-gov.png
json_schemas:
- name: AttributionFilesParam
  property_count: 1
  slug: cms-gov-attribution-files-param
- name: BulkResponseBody
  property_count: 6
  slug: cms-gov-bulk-response-body
- name: BundleResponse
  property_count: 4
  slug: cms-gov-bundle-response
- name: CapabilityStatement
  property_count: 35
  slug: cms-gov-capability-statement
- name: Code
  property_count: 3
  slug: cms-gov-code
- name: Cost
  property_count: 4
  slug: cms-gov-cost
- name: County
  property_count: 3
  slug: cms-gov-county
- name: Coverage
  property_count: 11
  slug: cms-gov-coverage
- name: CSRRequestEnum
  property_count: 0
  slug: cms-gov-csrrequest-enum
- name: DataVersion
  property_count: 2
  slug: cms-gov-data-version
- name: Dataset
  property_count: 11
  slug: cms-gov-dataset
- name: DrugCoverage
  property_count: 4
  slug: cms-gov-drug-coverage
- name: Drug
  property_count: 8
  slug: cms-gov-drug
- name: Eligibility
  property_count: 4
  slug: cms-gov-eligibility
- name: ExplanationOfBenefit
  property_count: 18
  slug: cms-gov-explanation-of-benefit
- name: ExtendedEnrollment
  property_count: 6
  slug: cms-gov-extended-enrollment
- name: FlattenedEnrollmentGroup
  property_count: 8
  slug: cms-gov-flattened-enrollment-group
- name: Household
  property_count: 5
  slug: cms-gov-household
- name: ICHRAResponse
  property_count: 2
  slug: cms-gov-ichraresponse
- name: Issuer
  property_count: 8
  slug: cms-gov-issuer
- name: JobCompletedResponse
  property_count: 5
  slug: cms-gov-job-completed-response
- name: LowestCostPlanHousehold
  property_count: 2
  slug: cms-gov-lowest-cost-plan-household
- name: LowestCostPlanResponse
  property_count: 4
  slug: cms-gov-lowest-cost-plan-response
- name: MaintenanceModeResponse
  property_count: 1
  slug: cms-gov-maintenance-mode-response
- name: MarketEnum
  property_count: 0
  slug: cms-gov-market-enum
- name: MarketYears
  property_count: 2
  slug: cms-gov-market-years
- name: NDJSON
  property_count: 0
  slug: cms-gov-ndjson
- name: NearbyProvider
  property_count: 3
  slug: cms-gov-nearby-provider
- name: Patient
  property_count: 11
  slug: cms-gov-patient
- name: PdpClientDTO
  property_count: 6
  slug: cms-gov-pdp-client-dto
- name: Place
  property_count: 3
  slug: cms-gov-place
- name: Plan
  property_count: 39
  slug: cms-gov-plan
- name: PlanSearchRequest
  property_count: 12
  slug: cms-gov-plan-search-request
- name: PovertyGuideline
  property_count: 2
  slug: cms-gov-poverty-guideline
- name: ProviderCoverage
  property_count: 5
  slug: cms-gov-provider-coverage
- name: Provider
  property_count: 9
  slug: cms-gov-provider
- name: QualityRating
  property_count: 10
  slug: cms-gov-quality-rating
- name: RateArea
  property_count: 2
  slug: cms-gov-rate-area
- name: StateMedicaid
  property_count: 12
  slug: cms-gov-state-medicaid
- name: State
  property_count: 12
  slug: cms-gov-state
- name: ZIPCounty
  property_count: 4
  slug: cms-gov-zipcounty
jsonld:
- class_count: 0
  name: Cms Gov Context
  property_count: 6
  slug: cms-gov-context
layout: provider
modified: '2026-05-25'
name: CMS — Centers for Medicare & Medicaid Services
nav: Providers
network: true
overview: 'CMS — Centers for Medicare & Medicaid Services publishes 39 API contracts, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including Articles API, Benchmarks API, Drugs API, and 53 more. Tagged areas include Healthcare, Medicare, Medicaid, FHIR, and Bulk Data.


  The CMS — Centers for Medicare & Medicaid Services catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  CMS — Centers for Medicare & Medicaid Services'' developer surface includes pricing, authentication, developer portal, support, sandbox, engineering blog, privacy policy, and 46 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 7
  name: CMS — Centers for Medicare & Medicaid Services Rate Limits
  slug: cms-gov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: CMS — Centers for Medicare & Medicaid Services — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: cms-gov-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: CMS — Centers for Medicare & Medicaid Services API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 2
    info: 0
    warn: 4
  slug: cms-gov-rules
scopes:
- name: CMS — Centers for Medicare & Medicaid Services Scopes
  scope_count: 5
  slug: cms-gov-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 16.6
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.01
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.4
    catalog_earned_first_party: 0.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 64.7
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 82.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cms-gov/cms-gov-2026-06-20T174633.png
security:
- kind: authentication
  name: CMS — Centers for Medicare & Medicaid Services Authentication
  slug: cms-gov-authentication
  summary_line: apiKey/http/mutualTLS/oauth2 · 4 schemes
- kind: domain-security
  name: CMS — Centers for Medicare & Medicaid Services Domain Security
  slug: cms-gov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: cms-authorize-beneficiary-bluebutton
  slug: cms-authorize-beneficiary-bluebutton
  url: https://artifacts.apis.io/cms-gov/skills/cms-authorize-beneficiary-bluebutton.md
- name: cms-search-marketplace-plans
  slug: cms-search-marketplace-plans
  url: https://artifacts.apis.io/cms-gov/skills/cms-search-marketplace-plans.md
slug: cms-gov
tags:
- Healthcare
- Medicare
- Medicaid
- FHIR
- Bulk Data
- Open Data
- Government
- Federal
- Claims
- Insurance
- ACA
- Marketplace
- Quality
- Health Insurance
- Federal Government
- Drug Spending
- Provider Data
- Quality Measures
- Claims Data
- Government Data
website: https://www.cms.gov/
---
