---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: The ADL 1.4 TEMPLATE API from EHRbase — 3 operation(s) for adl 1.4 template.
  name: EHRbase ADL 1.4 TEMPLATE API
  phrasing_intents:
  - id: getTemplatesClassic
    intent: List ADL 1.4 templates
    question: Which ADL 1.4 templates are available to define compositions?
  - id: createTemplateClassic
    intent: Upload an ADL 1.4 template
    question: How do I upload a new archetype template in ADL 1.4 format?
  - id: getTemplateClassic
    intent: Get an ADL 1.4 template
    question: What does a specific ADL 1.4 template contain?
  - id: getTemplateExample
    intent: Get a composition example for a template
    question: Can I get a sample composition that fits a given archetype template?
  phrasing_ops: 4
  slug: ehrbase-adl-1-4-template-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The ADL 2 TEMPLATE API from EHRbase — 2 operation(s) for adl 2 template.
  name: EHRbase ADL 2 TEMPLATE API
  phrasing_intents:
  - id: getTemplatesNew
    intent: List ADL2 templates
    question: Which ADL2 templates are available for authoring EHR templates?
  - id: createTemplateNew
    intent: Upload an ADL2 template
    question: How do I upload a new ADL2 template for authoring EHR templates?
  - id: getTemplateNew
    intent: Get an ADL2 template
    question: How do I fetch a specific ADL2 template by ID and version pattern?
  phrasing_ops: 3
  slug: ehrbase-adl-2-template-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Composition API from EHRbase — 1 operation(s) for admin - composition.
  name: EHRbase Admin - Composition API
  phrasing_intents:
  - id: deleteComposition_1
    intent: Delete a composition from an EHR
    question: How do I delete a composition from an EHR?
  phrasing_ops: 1
  slug: ehrbase-admin-composition-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Contribution API from EHRbase — 1 operation(s) for admin - contribution.
  name: EHRbase Admin - Contribution API
  phrasing_intents:
  - id: updateContribution
    intent: Update an administrative contribution
    question: How do I edit a contribution in an EHR?
  - id: deleteContribution
    intent: Delete an administrative contribution
    question: Can I delete an administrative contribution from an EHR?
  phrasing_ops: 2
  slug: ehrbase-admin-contribution-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Directory API from EHRbase — 1 operation(s) for admin - directory.
  name: EHRbase Admin - Directory API
  phrasing_intents:
  - id: deleteDirectory_1
    intent: Delete an entry from an EHR directory
    question: How do I remove an entry from an EHR directory?
  phrasing_ops: 1
  slug: ehrbase-admin-directory-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - EHR API from EHRbase — 1 operation(s) for admin - ehr.
  name: EHRbase Admin - EHR API
  phrasing_intents:
  - id: updateEhr
    intent: Update an EHR
    question: How do I update an existing EHR record?
  - id: deleteEhr
    intent: Delete an EHR
    question: How do I delete an EHR record?
  phrasing_ops: 2
  slug: ehrbase-admin-ehr-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: The Admin - Heartbeat API from EHRbase — 1 operation(s) for admin - heartbeat.
  name: EHRbase Admin - Heartbeat API
  phrasing_intents:
  - id: getStatus
    intent: Get the admin service status
    question: Is the EHRbase admin service up and responding?
  phrasing_ops: 1
  slug: ehrbase-admin-heartbeat-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Stored-Query API from EHRbase — 1 operation(s) for admin - stored-query.
  name: EHRbase Admin - Stored-Query API
  phrasing_intents:
  - id: deleteStoredQuery
    intent: Delete a stored query
    question: How do I remove a stored query from the admin API?
  phrasing_ops: 1
  slug: ehrbase-admin-stored-query-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Template API from EHRbase — 2 operation(s) for admin - template.
  name: EHRbase Admin - Template API
  phrasing_intents:
  - id: updateTemplate
    intent: Update a template
    question: How do I change an existing openEHR template?
  - id: deleteTemplate
    intent: Delete a template
    question: How do I delete one template?
  - id: deleteAllTemplates
    intent: Delete all templates
    question: How do I delete every template at once?
  phrasing_ops: 3
  slug: ehrbase-admin-template-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The COMPOSITION API from EHRbase — 5 operation(s) for composition.
  name: EHRbase COMPOSITION API
  phrasing_intents:
  - id: getComposition
    intent: Get an EHR composition at a point in time
    question: How do I read an EHR composition as it existed at a specific time?
  - id: updateComposition
    intent: Update an EHR composition
    question: How do I edit an existing EHR composition?
  - id: getComposition_1
    intent: Get a composition by ECIS UID (deprecated)
    question: Can I still read a composition by its ECIS UID?
  - id: update
    intent: Update a composition by ECIS UID (deprecated)
    question: Can I still update a composition by its ECIS UID?
  - id: delete
    intent: Delete a composition by ECIS UID (deprecated)
    question: Can I still delete a composition by its ECIS UID?
  - id: createComposition
    intent: Create an EHR composition
    question: How do I add a new composition to an EHR?
  - id: createComposition_1
    intent: Create a composition by ECIS UID (deprecated)
    question: Can I still create a composition by its ECIS UID?
  - id: deleteComposition
    intent: Delete an EHR composition
    question: How do I delete an old version of an EHR composition?
  phrasing_ops: 8
  slug: ehrbase-composition-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The CONTRIBUTION API from EHRbase — 2 operation(s) for contribution.
  name: EHRbase CONTRIBUTION API
  phrasing_intents:
  - id: createContribution
    intent: Create a contribution to an EHR
    question: How do I add a contribution to an electronic health record?
  - id: getContribution
    intent: Get a contribution by ID
    question: How do I fetch one contribution from an EHR by its UID?
  phrasing_ops: 2
  slug: ehrbase-contribution-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The DIRECTORY API from EHRbase — 2 operation(s) for directory.
  name: EHRbase DIRECTORY API
  phrasing_intents:
  - id: getFolderInDirectoryVersionAtTime
    intent: Get a folder in an EHR directory at a time
    question: How do I look up a folder in an EHR's directory as it was at a specific time?
  - id: updateDirectory
    intent: Update an EHR directory
    question: How do I change the structure of an EHR's directory?
  - id: createDirectory
    intent: Create an EHR directory
    question: How do I set up a new directory for an EHR?
  - id: deleteDirectory
    intent: Delete an EHR directory
    question: How do I remove the directory from an EHR?
  - id: getFolderInDirectory
    intent: Get a folder in an EHR directory version
    question: How do I read a folder inside an EHR directory at a given version?
  phrasing_ops: 5
  slug: ehrbase-directory-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The EHR API from EHRbase — 2 operation(s) for ehr.
  name: EHRbase EHR API
  phrasing_intents:
  - id: getEhrById
    intent: Get an electronic health record
    question: How do I fetch a patient's EHR by its id?
  - id: createEhrWithId
    intent: Create an EHR with a chosen id
    question: Can I create an EHR and choose its own id?
  - id: getEhrBySubject
    intent: Find an EHR by patient id and namespace
    question: Which EHR belongs to a patient in a given namespace?
  - id: createEhr
    intent: Create an EHR with a generated id
    question: How do I create a new EHR without choosing its id?
  phrasing_ops: 4
  slug: ehrbase-ehr-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The EHR_STATUS API from EHRbase — 2 operation(s) for ehr_status.
  name: EHRbase EHR STATUS API
  phrasing_intents:
  - id: getEhrStatusVersionByTime
    intent: Get the EHR_STATUS version at a time
    question: What was the EHR_STATUS of an EHR at a given point in time?
  - id: updateEhrStatus
    intent: Update an EHR_STATUS entry
    question: How do I update the EHR_STATUS of an EHR?
  - id: getEhrStatusByVersionId
    intent: Get an EHR status version
    question: Can I read a specific version of an EHR status?
  phrasing_ops: 3
  slug: ehrbase-ehr-status-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The QUERY API from EHRbase — 3 operation(s) for query.
  name: EHRbase QUERY API
  phrasing_intents:
  - id: executeStoredQuery
    intent: Run a stored AQL query by name and version
    question: How do I run a stored query by its qualified name and version?
  - id: executeStoredQuery_1
    intent: Run a stored AQL query by name and version (POST)
    question: Can I POST a stored query by qualified name and version?
  - id: executeStoredQuery_2
    intent: Run a stored AQL query by name
    question: How do I run a stored query by qualified name without a version?
  - id: executeStoredQuery_3
    intent: Run a stored query by name
    question: How do I execute a query I saved in EHRbase?
  - id: executeAdHocQuery
    intent: Run an ad-hoc AQL query
    question: How do I run an AQL query that isn't stored?
  - id: executeAdHocQuery_1
    intent: Run an ad-hoc AQL query (POST)
    question: Can I POST an AQL query instead of sending it as a GET parameter?
  phrasing_ops: 6
  slug: ehrbase-query-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: Heartbeat, Version info, Status
  name: EHRbase Status API
  phrasing_intents:
  - id: getEhrbaseStatus
    intent: Check the running EHRbase server status
    question: Is the EHRbase server up and responding?
  phrasing_ops: 1
  slug: ehrbase-status-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: The STORED_QUERY API from EHRbase — 3 operation(s) for stored_query.
  name: EHRbase STORED QUERY API
  phrasing_intents:
  - id: getStoredQueryVersion
    intent: Get a stored query by name and version
    question: What is the definition of a stored query at a specific version?
  - id: putStoredQuery
    intent: Store a stored query
    question: How do I store a reusable query in openEHR?
  - id: getStoredQueryList
    intent: List stored queries by name
    question: Which versions of a stored query are available?
  - id: putStoredQuery_1
    intent: Store a stored query without a version
    question: Can I store a query without naming a version?
  - id: getStoredQueryList_1
    intent: List all stored queries
    question: What stored queries are available in the repository?
  phrasing_ops: 5
  slug: ehrbase-stored-query-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: The TEMPLATE API from EHRbase — 3 operation(s) for template.
  name: EHRbase TEMPLATE API
  phrasing_intents:
  - id: getWebTemplate
    intent: Get a template's web template (deprecated)
    question: Is there still a deprecated endpoint that returns a template's web template?
  - id: getTemplate
    intent: Get the legacy ADL1.4 template
    question: How do I fetch the old ADL1.4 template by ID?
  - id: getTemplateExample_1
    intent: Generate a legacy example from an ADL1.4 template
    question: Can I get an example instance from an ADL1.4 template with the legacy call?
  phrasing_ops: 3
  slug: ehrbase-template-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The VERSIONED_COMPOSITION API from EHRbase — 4 operation(s) for versioned_composition.
  name: EHRbase VERSIONED COMPOSITION API
  phrasing_intents:
  - id: retrieveVersionedCompositionByVersionedObjectUid
    intent: Get a versioned composition
    question: How do I fetch a versioned composition by its UID?
  - id: retrieveVersionOfCompositionByTime
    intent: Get a composition version at a time
    question: How do I see what a composition looked like at a past moment?
  - id: retrieveVersionOfCompositionByVersionUid
    intent: Get a composition version by its version UID
    question: How do I fetch one exact composition revision when I already know its version UID?
  - id: retrieveVersionedCompositionRevisionHistoryByEhr
    intent: List a versioned composition's revision history
    question: Who changed a versioned composition and when, over time?
  phrasing_ops: 4
  slug: ehrbase-versioned-composition-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The VERSIONED_EHR_STATUS API from EHRbase — 4 operation(s) for versioned_ehr_status.
  name: EHRbase VERSIONED EHR STATUS API
  phrasing_intents:
  - id: retrieveVersionedEhrStatusByEhr
    intent: Get the current versioned EHR status
    question: What is the current versioned EHR status for an EHR?
  - id: retrieveVersionOfEhrStatusByTime
    intent: Get a versioned EHR status as of a time
    question: Can I get the versioned EHR status as it was at a past moment?
  - id: retrieveVersionOfEhrStatusByVersionUid
    intent: Get a versioned EHR status by version id
    question: Can I fetch a specific versioned EHR status by its version id?
  - id: retrieveVersionedEhrStatusRevisionHistoryByEhr
    intent: List the revision history of an EHR status
    question: Which versions has the EHR status gone through?
  phrasing_ops: 4
  slug: ehrbase-versioned-ehr-status-api
artifact_total: 33
asyncapis:
- description: ''
  name: Ehrbase Event Trigger Webhooks
  slug: ehrbase-event-trigger-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ehrbase/capabilities/ehrbase-capability-edges.yml
  title: EHRbase Business Capability Map
  type: CapabilityMap
  url: capabilities/ehrbase-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ehrbase/overlays/ehrbase-openehr-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ehrbase-openehr-rest-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ehrbase/overlays/ehrbase-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ehrbase-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ehrbase/overlays/ehrbase-status-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ehrbase-status-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://ehrbase.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ehrbase.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ehrbase.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ehrbase.org/api/hip-ehrbase/openehr
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ehrbase.org/docs/EHRbase/Installation
- group: operate
  title: ''
  type: Support
  url: https://discourse.openehr.org/tag/ehrbase
- group: company
  title: ''
  type: Blog
  url: https://www.ehrbase.org/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ehrbase
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ehrbase/ehrbase
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ehrbase.org/privacy-policy/
- group: commercial
  title: ''
  type: License
  url: https://github.com/ehrbase/ehrbase/blob/develop/LICENSE
- group: operate
  href: https://artifacts.apis.io/ehrbase/changelog/ehrbase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ehrbase-changelog.yml
- group: design
  href: https://artifacts.apis.io/ehrbase/lifecycle/ehrbase-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ehrbase-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ehrbase/lifecycle/ehrbase-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ehrbase-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ehrbase/authentication/ehrbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ehrbase-authentication.yml
- group: design
  href: https://artifacts.apis.io/ehrbase/conventions/ehrbase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ehrbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/ehrbase/conventions/ehrbase-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ehrbase-conventions.yml
- group: design
  href: https://artifacts.apis.io/ehrbase/errors/ehrbase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ehrbase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ehrbase/data-model/ehrbase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ehrbase-data-model.yml
- group: design
  href: https://artifacts.apis.io/ehrbase/conformance/ehrbase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ehrbase-conformance.yml
- group: build
  href: https://artifacts.apis.io/ehrbase/packages/ehrbase-packages.yml
  title: ''
  type: Packages
  url: packages/ehrbase-packages.yml
- group: build
  href: https://artifacts.apis.io/ehrbase/packages/ehrbase-packages.yml
  title: ''
  type: SDKs
  url: packages/ehrbase-packages.yml
- group: build
  href: https://artifacts.apis.io/ehrbase/cli/ehrbase-cli.yml
  title: ''
  type: CLI
  url: cli/ehrbase-cli.yml
- group: start
  href: https://artifacts.apis.io/ehrbase/sandbox/ehrbase-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ehrbase-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/ehrbase/plans/ehrbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ehrbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ehrbase/rate-limits/ehrbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ehrbase-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ehrbase/llms/ehrbase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ehrbase-llms.txt
- group: agent
  href: https://artifacts.apis.io/ehrbase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ehrbase/well-known/ehrbase-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ehrbase-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ehrbase/mcp/ehrbase-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ehrbase-mcp.yml
- group: build
  href: https://artifacts.apis.io/ehrbase/mcp/ehrbase-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ehrbase-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/ehrbase/asyncapi/ehrbase-event-trigger-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ehrbase-event-trigger-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/ehrbase/security/ehrbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ehrbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ehrbase/security/ehrbase-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ehrbase-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ehrbase/security/ehrbase-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ehrbase-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/ehrbase/privacy/ehrbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ehrbase-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/ehrbase/data-license/ehrbase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ehrbase-data-license.yml
created: '2026-09-02'
description: EHRbase is an open source openEHR Clinical Data Repository (CDR) - a standards-based backend for storing, versioning and querying structured clinical data. It implements the official openEHR REST API (ITS-REST 1.0.2) against openEHR Reference Model 1.1.0, is queried with the Archetype Query Language (AQL), and adds Simplified Data Template projections (flat and structured JSON web templates) that make deeply nested openEHR compositions practical to write against. It is Apache-2.0 software each organization self-hosts - no vendor API host, no signup, no metering - maintained by vitagroup AG with the openEHR community, with a commercial distribution (HIP EHRbase) adding multi-tenancy, IHE ATNA audit logging, AQL event triggers, Saga-pattern transaction compensation and SLAs. A public credential-free sandbox at sandkiste.ehrbase.org serves its live OpenAPI 3.1.0 contract of 63 operations.
finops:
- has_sources: true
  method: derived
  name: EHRbase Finops
  primary_unit: ''
  service_category: ''
  slug: ehrbase-finops
  template: true
image: https://raw.githubusercontent.com/ehrbase/ehrbase/develop/ehrbase.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.ehrbase.org requiring OAuth.
  name: EHRbase MCP Server
  slug: ehrbase-mcp-yml
modified: '2026-09-02'
name: EHRbase
nav: Providers
network: true
overview: 'EHRbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including ADL 1.4 TEMPLATE API, ADL 2 TEMPLATE API, Admin - Composition API, and 17 more. Tagged areas include Company, Healthcare, Health IT, Electronic Health Records, and Clinical Data.


  The EHRbase catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  EHRbase''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 34 more developer resources.'
plans:
- name: EHRbase Plans Pricing
  plan_count: 2
  slug: ehrbase-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: EHRbase Rate Limits
  slug: ehrbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: EHRbase API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 8
  slug: ehrbase-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    - against: base
      contribution: 4.76
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.68
  coverage:
    artifact_dirs: 36
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 52.0
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 42.9
  open_source:
    applies: true
    score: 100.0
  previous_composite: 57.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ehrbase/ehrbase-2026-10-11T104059.png
security:
- kind: authentication
  name: EHRbase Authentication
  slug: ehrbase-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: EHRbase Domain Security
  slug: ehrbase-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: EHRbase Vulnerability Disclosure
  slug: ehrbase-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: ehrbase-create-and-populate-ehr
  slug: ehrbase-create-and-populate-ehr
  url: https://artifacts.apis.io/ehrbase/skills/ehrbase-create-and-populate-ehr.md
- name: ehrbase-manage-templates
  slug: ehrbase-manage-templates
  url: https://artifacts.apis.io/ehrbase/skills/ehrbase-manage-templates.md
- name: ehrbase-query-with-aql
  slug: ehrbase-query-with-aql
  url: https://artifacts.apis.io/ehrbase/skills/ehrbase-query-with-aql.md
- name: ehrbase-update-composition-safely
  slug: ehrbase-update-composition-safely
  url: https://artifacts.apis.io/ehrbase/skills/ehrbase-update-composition-safely.md
slug: ehrbase
tags:
- Company
- Healthcare
- Health IT
- Electronic Health Records
- Clinical Data
- openEHR
- Interoperability
- Open Source
- Database
- Standards
website: https://ehrbase.org/
---
