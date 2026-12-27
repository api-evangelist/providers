---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Google Cloud Data Catalog Agentic Access
  operation_count: 53
  slug: google-cloud-data-catalog-agentic-access
  summary_line: 53 operations · 29 acting
api_count: 6
apis:
- description: Google-managed remote Model Context Protocol server for the Data Lineage API (Preview), exposing the search_lineage tool over Streamable HTTP for querying upstream and downstream lineage graphs.
  name: Data Lineage Remote MCP Server
  slug: data-lineage-mcp-server
- baseURL: https://datacatalog.googleapis.com
  baseurl_source: declared
  description: The Catalog API from Google Cloud Data Catalog — 1 operation(s) for catalog.
  name: Google Cloud Data Catalog Catalog API
  phrasing_intents:
  - id: datacatalog.catalog.search
    intent: Search the Data Catalog
    question: How do I find data entries in Data Catalog with a keyword?
  phrasing_ops: 1
  slug: google-cloud-data-catalog-catalog-api
- baseURL: https://datalineage.googleapis.com
  baseurl_source: declared
  description: The Folders API from Google Cloud Data Catalog — 1 operation(s) for folders.
  name: Google Cloud Data Catalog Folders API
  phrasing_intents:
  - id: datalineage.folders.locations.config.patch
    intent: Update the lineage config for a folder
    question: How do I change how lineage is ingested for a folder?
  - id: datalineage.folders.locations.config.get
    intent: Get the lineage config for a folder
    question: What lineage ingestion settings are configured for a folder?
  phrasing_ops: 2
  slug: google-cloud-data-catalog-folders-api
- baseURL: https://datacatalog.googleapis.com
  baseurl_source: declared
  description: The Organizations API from Google Cloud Data Catalog — 4 operation(s) for organizations.
  name: Google Cloud Data Catalog Organizations API
  phrasing_intents:
  - id: datacatalog.organizations.locations.retrieveEffectiveConfig
    intent: Get the effective migration config for a location
    question: What migration setting is in effect for my organization's location, if any?
  - id: datacatalog.organizations.locations.setConfig
    intent: Set the migration config for a location
    question: How do I opt an organization's location into the Dataplex Universal Catalog migration?
  - id: datacatalog.organizations.locations.retrieveConfig
    intent: Get a migration config location
    question: What Data Catalog to Dataplex migration configs exist for my organization?
  - id: datalineage.organizations.locations.config.patch
    intent: Update a location's lineage config
    question: How do I change how lineage is ingested for a location?
  - id: datalineage.organizations.locations.config.get
    intent: Get a lineage location config
    question: How is lineage configured for a given location in my organization?
  phrasing_ops: 5
  slug: google-cloud-data-catalog-organizations-api
- baseURL: https://datacatalog.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Data Catalog — 29 operation(s) for projects.
  name: Google Cloud Data Catalog Projects API
  phrasing_intents:
  - id: datacatalog.projects.locations.setConfig
    intent: Set the Dataplex migration config for a project
    question: How do I opt a project into the Dataplex Universal Catalog migration?
  - id: datacatalog.projects.locations.retrieveEffectiveConfig
    intent: Get the effective Dataplex migration config
    question: What migration config is in effect for my project, including inherited settings?
  - id: datacatalog.projects.locations.operations.list
    intent: List long-running operations
    question: Which long-running operations are in progress for my project?
  - id: datacatalog.projects.locations.operations.get
    intent: Get a long-running operation
    question: Has my long-running operation finished yet?
  - id: datacatalog.projects.locations.operations.delete
    intent: Delete a long-running operation
    question: Can I remove an old long-running operation record?
  - id: datacatalog.projects.locations.operations.cancel
    intent: Cancel a long-running operation
    question: Can I stop a long-running operation that is still running?
  - id: datacatalog.projects.locations.taxonomies.export
    intent: Export taxonomies as protocol buffers
    question: How do I export taxonomies so I can import them elsewhere?
  - id: datacatalog.projects.locations.taxonomies.delete
    intent: Delete a taxonomy and its policy tags
    question: Can I delete a taxonomy along with all its policy tags?
  phrasing_ops: 45
  slug: google-cloud-data-catalog-projects-api
artifact_total: 43
collections:
- collection_type: postman
  name: Google Cloud Data Catalog API
  slug: postman-google-cloud-data-catalog-catalog-api
- collection_type: postman
  name: Google Cloud Data Catalog Entries API
  slug: postman-google-cloud-data-catalog-entries-api
- collection_type: postman
  name: Google Cloud Data Catalog EntryGroups API
  slug: postman-google-cloud-data-catalog-entrygroups-api
- collection_type: postman
  name: Google Cloud Data Catalog TagTemplates API
  slug: postman-google-cloud-data-catalog-tagtemplates-api
- collection_type: open
  name: Google Cloud Data Catalog API
  slug: open-google-cloud-data-catalog-catalog-api
- collection_type: open
  name: Google Cloud Data Catalog Entries API
  slug: open-google-cloud-data-catalog-entries-api
- collection_type: open
  name: Google Cloud Data Catalog EntryGroups API
  slug: open-google-cloud-data-catalog-entrygroups-api
- collection_type: open
  name: Google Cloud Data Catalog TagTemplates API
  slug: open-google-cloud-data-catalog-tagtemplates-api
- collection_type: open
  name: Google Cloud Data Catalog API
  slug: open-google-cloud-data-catalog
common:
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-452358027:1794455793763140
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/rules/google-cloud-data-catalog-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-data-catalog-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/rules/google-cloud-data-catalog-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-data-catalog-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/vocabulary/google-cloud-data-catalog-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-data-catalog-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/data-model/google-cloud-data-catalog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-data-catalog-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/conventions/google-cloud-data-catalog-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-data-catalog-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/conventions/google-cloud-data-catalog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-data-catalog-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cloud.google.com/data-catalog/docs/deprecations
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/lifecycle/google-cloud-data-catalog-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-data-catalog-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/errors/google-cloud-data-catalog-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-data-catalog-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/conformance/google-cloud-data-catalog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-data-catalog-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-data-catalog/llms/google-cloud-data-catalog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-data-catalog-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-data-catalog/mcp/google-cloud-data-catalog-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-cloud-data-catalog-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-catalog/well-known/google-cloud-data-catalog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-data-catalog-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-data-catalog/well-known/google-cloud-data-catalog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-data-catalog-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-data-catalog/hosts/google-cloud-data-catalog-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-data-catalog-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-data-catalog/packages/google-cloud-data-catalog-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-data-catalog-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.google.com/data-catalog/docs/quickstarts/quickstart-search-tag
- group: commercial
  href: https://artifacts.apis.io/google-cloud-data-catalog/plans/google-cloud-data-catalog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-data-catalog-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-data-catalog/rate-limits/google-cloud-data-catalog-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-data-catalog-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-data-catalog/finops/google-cloud-data-catalog-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-data-catalog-finops.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-data-catalog/capabilities/google-cloud-data-catalog-capability-edges.yml
  title: Google Cloud Data Catalog Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-data-catalog-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-data-catalog/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-data-catalog/agentic-access/google-cloud-data-catalog-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-data-catalog-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-catalog/security/google-cloud-data-catalog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-data-catalog-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-catalog/security/google-cloud-data-catalog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-data-catalog-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-catalog/authentication/google-cloud-data-catalog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-data-catalog-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-data-catalog/scopes/google-cloud-data-catalog-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-data-catalog-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/data-catalog
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/data-catalog/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/data-catalog/docs/concepts/iam
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/data-catalog/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/data-catalog/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-data-catalog/json-ld/google-cloud-data-catalog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-data-catalog-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-data-catalog/terms/google-cloud-data-catalog-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-data-catalog-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-data-catalog/eligibility/google-cloud-data-catalog-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-data-catalog-eligibility.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/data-catalog/docs/reference/rest
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.cloud.google.com/data-catalog/docs/release-notes
- group: build
  title: ''
  type: SDKs
  url: https://docs.cloud.google.com/data-catalog/docs/reference/libraries
created: '2026-03-13'
description: Google Cloud Data Catalog is a fully managed, scalable metadata management service that helps organizations discover, understand, and manage their data. It provides a unified view of data assets across Google Cloud and allows users to search, tag, and classify data resources.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Data Catalog Finops
  primary_unit: dcu per unit time
  service_category: ''
  slug: google-cloud-data-catalog-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-data-catalog.png
json_schemas:
- name: Google Cloud Data Catalog Entry
  property_count: 10
  slug: google-cloud-data-catalog-entry
- name: GoogleCloudDatacatalogLineageConfigmanagementV1Config
  property_count: 3
  slug: google-cloud-data-catalog-google-cloud-datacatalog-lineage-configmanagement-v1-config
- name: GoogleCloudDatacatalogLineageV1LineageEvent
  property_count: 4
  slug: google-cloud-data-catalog-google-cloud-datacatalog-lineage-v1-lineage-event
- name: GoogleCloudDatacatalogLineageV1Process
  property_count: 4
  slug: google-cloud-data-catalog-google-cloud-datacatalog-lineage-v1-process
- name: GoogleCloudDatacatalogLineageV1Run
  property_count: 6
  slug: google-cloud-data-catalog-google-cloud-datacatalog-lineage-v1-run
- name: GoogleCloudDatacatalogLineageV1SearchLinksRequest
  property_count: 6
  slug: google-cloud-data-catalog-google-cloud-datacatalog-lineage-v1-search-links-request
- name: GoogleCloudDatacatalogV1MigrationConfig
  property_count: 3
  slug: google-cloud-data-catalog-google-cloud-datacatalog-v1-migration-config
- name: GoogleCloudDatacatalogV1OrganizationConfig
  property_count: 1
  slug: google-cloud-data-catalog-google-cloud-datacatalog-v1-organization-config
- name: GoogleCloudDatacatalogV1PolicyTag
  property_count: 5
  slug: google-cloud-data-catalog-google-cloud-datacatalog-v1-policy-tag
- name: GoogleCloudDatacatalogV1SearchCatalogRequest
  property_count: 6
  slug: google-cloud-data-catalog-google-cloud-datacatalog-v1-search-catalog-request
- name: GoogleCloudDatacatalogV1SearchCatalogResponse
  property_count: 4
  slug: google-cloud-data-catalog-google-cloud-datacatalog-v1-search-catalog-response
- name: GoogleCloudDatacatalogV1SetConfigRequest
  property_count: 2
  slug: google-cloud-data-catalog-google-cloud-datacatalog-v1-set-config-request
- name: GoogleCloudDatacatalogV1Taxonomy
  property_count: 7
  slug: google-cloud-data-catalog-google-cloud-datacatalog-v1-taxonomy
- name: GoogleLongrunningOperation
  property_count: 5
  slug: google-cloud-data-catalog-google-longrunning-operation
- name: ListOperationsResponse
  property_count: 3
  slug: google-cloud-data-catalog-list-operations-response
- name: Operation
  property_count: 5
  slug: google-cloud-data-catalog-operation
- name: Policy
  property_count: 3
  slug: google-cloud-data-catalog-policy
jsonld:
- class_count: 12
  name: Google Cloud Data Catalog Context
  property_count: 1
  slug: google-cloud-data-catalog-context
layout: provider
mcp_servers:
- description: Remote MCP server at datalineage.googleapis.com requiring OAuth; 1 tool listed.
  name: Data lineage remote MCP server
  slug: data-lineage-remote-mcp-server
modified: '2026-11-11'
name: Google Cloud Data Catalog
nav: Providers
network: true
overview: 'Google Cloud Data Catalog publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Folders API, Organizations API, and 2 more. Tagged areas include Data Catalog, Data Governance, Google Cloud, and Metadata.


  The Google Cloud Data Catalog catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Data Catalog''s developer surface includes sandbox, getting-started guide, authentication, developer portal, documentation, pricing, support, and 40 more developer resources.'
plans:
- name: Google Cloud Data Catalog Plans Pricing
  plan_count: 8
  slug: google-cloud-data-catalog-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Google Cloud Data Catalog Rate Limits
  slug: google-cloud-data-catalog-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Data Catalog — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-data-catalog-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud Data Catalog API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: google-cloud-data-catalog-rules
scopes:
- name: Google Cloud Data Catalog Scopes
  scope_count: 3
  slug: google-cloud-data-catalog-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.12
  coverage:
    artifact_dirs: 41
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 68.6
    discoverability: 81.7
    operational_transparency: 78.6
  previous_composite: 72.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-data-catalog/google-cloud-data-catalog-2026-06-20T182058.png
security:
- kind: authentication
  name: Google Cloud Data Catalog Authentication
  slug: google-cloud-data-catalog-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Data Catalog Domain Security
  slug: google-cloud-data-catalog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Data Catalog Vulnerability Disclosure
  slug: google-cloud-data-catalog-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-data-catalog
tags:
- Data Catalog
- Data Governance
- Google Cloud
- Metadata
website: https://www.google.com/
---
