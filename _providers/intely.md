---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Intely Agentic Access
  operation_count: 63
  slug: intely-agentic-access
  summary_line: 63 operations · 37 acting
api_count: 1
apis:
- baseURL: https://api.intely.io/v1
  baseurl_source: declared
  description: The App API allows you to retrieve a list of authenticated vendors and applications from the Intely Platform. App is the system that is going to be accessed (e.g. Cerner, Epic, etc.) and instance is t
  name: Intely Apps API
  phrasing_intents:
  - id: getAppInstances
    intent: List all app instances
    question: Which app instances do I have access to across all apps?
  - id: getAppByAppId
    intent: Get an app's details
    question: What are the details of a specific app?
  - id: postAppByAppIdInstance
    intent: Create an app instance
    question: How do I create a new instance of an app?
  - id: getAppByAppIdInstanceByInstanceId
    intent: Get an app instance
    question: What are the details of one app instance?
  - id: patchAppByAppIdInstanceByInstanceId
    intent: Replace an app instance's data
    question: Can I overwrite all the data on an app instance at once?
  - id: deleteAppByAppIdInstanceByInstanceId
    intent: Delete an app instance
    question: How do I delete an app instance?
  - id: patchAppByAppIdInstanceByInstanceIdFieldByFieldId
    intent: Set one app instance field
    question: How do I set a single field on an app instance?
  - id: postAppByAppIdInstanceByInstanceIdRequestByResourceIdByActionId
    intent: Execute an action on an app instance
    question: How do I run an action on an app instance?
  phrasing_ops: 16
  slug: intely-apps-api
- baseURL: https://api.intely.io/v1
  baseurl_source: declared
  description: The Connect API helps you retrieve and programmatically execute pre-built data integration workflows. Before accessing Connect routes, please make sure you have pre-configured an integration in the In
  name: Intely Connect API
  phrasing_intents:
  - id: getIntegrationByIntegrationId
    intent: Get an integration
    question: What does a specific integration do and what status is it in?
  - id: postIntegrationByIntegrationIdExecute
    intent: Run an integration asynchronously
    question: How do I kick off an integration and get notified by email when it finishes?
  - id: postIntegrationByIntegrationIdExecuteSync
    intent: Run an integration synchronously
    question: Can I run an integration and wait for its result in one call?
  - id: getIntegrations
    intent: List integrations
    question: Which integrations can I access?
  - id: postScriptByScriptIdExecute
    intent: Run a script asynchronously
    question: How do I run a script and get a callback when it's done?
  - id: postScriptByScriptIdExecuteSync
    intent: Run a script synchronously
    question: Can I run a script and wait for its result in one call?
  phrasing_ops: 6
  slug: intely-connect-api
- baseURL: https://api.intely.io/v1
  baseurl_source: declared
  description: The data processor module allows you to run intensive operations in high performant containers.
  name: Intely Data Processor API
  phrasing_intents:
  - id: getDataProcessorJobByJobId
    intent: Get a data processor job
    question: How do I look up the details of one data processor job?
  - id: postDataProcessorJobByJobIdExecute
    intent: Run a data processor job asynchronously
    question: How do I kick off a data processor job and get its execution right away?
  - id: postDataProcessorJobByJobIdExecuteSync
    intent: Run a data processor job synchronously
    question: Is there a way to run a data processor job and wait for it to finish before continuing?
  - id: getDataProcessorJobs
    intent: List data processor jobs
    question: What jobs can my organization run with the data processor?
  phrasing_ops: 4
  slug: intely-data-processor-api
- baseURL: https://api.intely.io/v1
  baseurl_source: declared
  description: The Forms API helps you retrieve form related data including workspaces, forms, form fields, and submissions. The Forms API also contains routes to integrate with Zapier and subscribe to the submissio
  name: Intely Forms API
  phrasing_intents:
  - id: getFormsApiKeyValidate
    intent: Validate an API key
    question: How do I check that my API key is valid before sending form submissions?
  - id: getFormsApiFormAll
    intent: List forms in a workspace
    question: What forms exist in my workspace?
  - id: getFormsApiFormFieldsByFormId
    intent: Get the fields of a form
    question: What fields does a particular form have?
  - id: getFormsApiFormSubmissionByFormId
    intent: List submissions for a form
    question: Who has submitted a given form and what did they submit?
  - id: getFormsApiFormByFormId
    intent: Get a form's details
    question: What are the details of a specific form?
  - id: getFormsApiWorkspaceAll
    intent: List workspaces
    question: Which workspaces do I have access to?
  - id: postFormsZapierAdd
    intent: Add a Zapier webhook to a form
    question: How do I send form submissions to Zapier automatically?
  - id: getFormsZapierFormFieldsByFormId
    intent: Get a form's fields in Zapier format
    question: What field names does Zapier expect for a form?
  phrasing_ops: 11
  slug: intely-forms-api
- baseURL: https://api.intely.io/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Identity Management API routes authenticate endpoint access for a user wanting to make requests to Intely API.
  name: Intely Identity Management API
  phrasing_intents:
  - id: getCurrentUserValidate
    intent: Validate a user token
    question: Is my current user token still valid?
  - id: getJwks
    intent: Get the JWKS public key set
    question: Where do I get the public keys for verifying JWTs?
  - id: postNoauthUserLoginMcpToken
    intent: Get an MCP server token from a PAT
    question: How do I exchange a personal access token for an MCP server authorization token?
  - id: postNoauthUserLoginToken
    intent: Get a user token from a PAT
    question: How do I get a short-lived user token from a personal access token?
  phrasing_ops: 4
  slug: intely-identity-management-api
- baseURL: https://api.intely.io/v1
  baseurl_source: declared
  description: 'The Rosetta API helps you retrieve and programmatically execute pre-built data conversions, mappings, and comparisons that were created in the Intely Platform. Before accessing Rosetta routes, please '
  name: Intely Rosetta API
  phrasing_intents:
  - id: getRosettaComparisonByComparisonId
    intent: Get a Rosetta comparison
    question: What does a Rosetta comparison contain?
  - id: postRosettaComparisonByComparisonIdExecute
    intent: Run a Rosetta comparison asynchronously
    question: How do I compare two data sets with a Rosetta comparison and get notified when it finishes?
  - id: postRosettaComparisonByComparisonIdExecuteSync
    intent: Run a Rosetta comparison synchronously
    question: Can I compare data synchronously and wait up to 60 seconds for the result?
  - id: getRosettaComparisons
    intent: List Rosetta comparisons
    question: Which Rosetta comparisons do I have access to?
  - id: getRosettaMappingByMappingId
    intent: Get a Rosetta mapping
    question: What does a Rosetta mapping define?
  - id: postRosettaMappingByMappingIdExecute
    intent: Convert data with a Rosetta mapping asynchronously
    question: How do I convert data with a Rosetta mapping and get notified when it finishes?
  - id: postRosettaMappingByMappingIdExecuteSync
    intent: Run a Rosetta mapping synchronously
    question: Can I convert data using a Rosetta mapping and wait for the result in the same call?
  - id: getRosettaMappings
    intent: List Rosetta mappings
    question: Which Rosetta mappings do I have access to?
  phrasing_ops: 8
  slug: intely-rosetta-api
- baseURL: https://api.intely.io/v1
  baseurl_source: declared
  description: Routes that handle file storage.
  name: Intely Storage API
  phrasing_intents:
  - id: postStorageDirectory
    intent: Create a directory in file storage
    question: How do I create a folder in my organization's file storage?
  - id: deleteStorageDirectory
    intent: Delete a directory from file storage
    question: How do I delete a folder from my organization's file storage?
  - id: getStorageDirectoryFiles
    intent: List the files in a directory
    question: What files are stored in a particular directory?
  - id: postStorageFileCopy
    intent: Copy a file to another directory
    question: How do I copy a file to a different folder in storage?
  - id: deleteStorageFileDelete
    intent: Delete a stored file
    question: How do I remove a file from my organization's file storage?
  - id: postStorageFileDownload
    intent: Request a download link for a stored file
    question: Can I get a download link for a file in my organization's storage?
  - id: patchStorageFileMove
    intent: Move a file to another directory
    question: How do I move a file to a different folder in storage?
  - id: patchStorageFileRename
    intent: Rename a file
    question: How do I rename a file in storage?
  phrasing_ops: 13
  slug: intely-storage-api
- baseURL: https://api.intely.io/v1
  baseurl_source: declared
  description: Routes that handle webhooks.
  name: Intely Webhooks API
  phrasing_intents:
  - id: postWebhookByWebhookIdAppByAppIdInstanceByInstanceId
    intent: Execute a webhook for an app instance
    question: How do I trigger a webhook on an app instance?
  phrasing_ops: 1
  slug: intely-webhooks-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/intely/agentic-access/intely-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intely-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/intely/plans/intely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intely-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intely/rules/intely-rules.yml
  title: ''
  type: Spectral
  url: rules/intely-rules.yml
- group: design
  href: https://artifacts.apis.io/intely/json-ld/intely-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/intely-context.jsonld
- group: design
  href: https://artifacts.apis.io/intely/vocabulary/intely-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intely-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/intely/data-model/intely-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intely-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.intely.io/security
- group: auth
  href: https://artifacts.apis.io/intely/authentication/intely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intely-authentication.yml
- group: design
  href: https://artifacts.apis.io/intely/errors/intely-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intely-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intely/conformance/intely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intely-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intely/llms/intely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intely-llms.txt
- group: other
  href: https://artifacts.apis.io/intely/hosts/intely-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intely-hosts.yml
- group: other
  href: https://artifacts.apis.io/intely/vendors/intely-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intely-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.intely.io/post-category/media
- group: other
  title: ''
  type: Leadership
  url: https://www.intely.io/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://documentation.intely.io/changelog
- group: auth
  href: https://artifacts.apis.io/intely/security/intely-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intely-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/intely/security/intely-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intely-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/intely/security/intely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intely.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.intely.io/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.intely.io/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.intely.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.intely.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.intely.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.intely.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.intely.io/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intely.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intely.io/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.intely.io/security
- group: commercial
  href: https://artifacts.apis.io/intely/terms/intely-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intely-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intely/eligibility/intely-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intely-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/intely/ai-preferences/intely-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/intely-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/intely/data-license/intely-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intely-data-license.yml
created: '2026-10-20'
description: Intely provides a low‑code platform that enables businesses to build, deploy, and manage custom applications and workflows without extensive programming. Their API offers endpoints for authentication, data retrieval, form handling, webhook management, and integration with third‑party services. The platform emphasizes security with JWKS support, detailed documentation, and a developer portal. Intely serves enterprises seeking rapid digital transformation and automation solutions.
finops:
- has_sources: true
  method: derived
  name: Intely Finops
  primary_unit: subscription
  service_category: ''
  slug: intely-finops
  template: false
image: https://cdn.prod.website-files.com/68b72e0539649d69794ca0ae/6aadaaf2b54d6e2e6af21ce6_intely-og-a-dark-minimal.png
json_schemas:
- name: AppInstance
  property_count: 14
  slug: intely-app-instance
- name: App
  property_count: 17
  slug: intely-app
- name: DataProcessorJobExecution
  property_count: 20
  slug: intely-data-processor-job-execution
- name: DataProcessorJob
  property_count: 19
  slug: intely-data-processor-job
- name: FormField
  property_count: 9
  slug: intely-form-field
- name: Form
  property_count: 7
  slug: intely-form
- name: FormSubmission
  property_count: 4
  slug: intely-form-submission
- name: Integration
  property_count: 11
  slug: intely-integration
- name: RosettaComparison
  property_count: 12
  slug: intely-rosetta-comparison
- name: RosettaMapping
  property_count: 11
  slug: intely-rosetta-mapping
- name: TokenPayload
  property_count: 9
  slug: intely-token-payload
- name: ZapierFormField
  property_count: 11
  slug: intely-zapier-form-field
jsonld:
- class_count: 16
  name: Intely Context
  property_count: 114
  slug: intely-context
layout: provider
modified: '2026-10-20'
name: Intely
nav: Providers
network: true
overview: 'Intely publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Apps API, Connect API, Data Processor API, and 5 more. Tagged areas include Company, Low-Code, Automation, API Platform, and Enterprise.


  The Intely catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Intely''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: Intely Plans Pricing
  plan_count: 2
  slug: intely-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Intely API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 4
  slug: intely-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.0
  coverage:
    artifact_dirs: 33
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 76.3
    developer_ergonomics: 30.2
    discoverability: 76.8
    operational_transparency: 16.7
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/intely/intely-2026-11-03T133920.png
security:
- kind: authentication
  name: Intely Authentication
  slug: intely-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Intely Domain Security
  slug: intely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Intely Vulnerability Disclosure
  slug: intely-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Intely Trust Center
  slug: intely-trust-center
  summary_line: SOC 2, HIPAA
slug: intely
tags:
- Company
- Low-Code
- Automation
- API Platform
- Enterprise
website: https://intely.io/
---
