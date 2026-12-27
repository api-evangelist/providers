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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 3
  name: abm-dev Agentic Access
  operation_count: 70
  slug: abm-dev-agentic-access
  summary_line: 70 operations · 33 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.abm.dev
  baseurl_source: declared
  description: Orchestrate multi-step outreach campaigns that combine people-finding, enrichment, and CRM writeback
  name: abm-dev Campaigns API
  phrasing_intents:
  - id: previewCampaign
    intent: Preview a campaign before launching
    question: How many credits will a campaign cost before I launch it?
  - id: confirmCampaign
    intent: Confirm and start a campaign
    question: How do I start a campaign once I've previewed it?
  - id: listCampaigns
    intent: List campaigns
    question: Which campaigns has my organization run?
  - id: getCampaign
    intent: Get a campaign's status and progress
    question: How far along is a particular campaign?
  - id: cancelCampaign
    intent: Cancel a running campaign
    question: Can I stop a campaign that is still running?
  - id: streamCampaign
    intent: Stream a campaign's progress in real time
    question: Can I watch a campaign's progress as it runs?
  - id: getCampaignResults
    intent: Get the candidates a campaign found
    question: Which people did my campaign find?
  - id: approveCampaignCandidates
    intent: Approve candidates for enrichment and CRM writeback
    question: How do I approve the people a campaign found?
  phrasing_ops: 9
  slug: abm-dev-campaigns-api
- baseURL: https://api.abm.dev
  baseurl_source: declared
  description: CRM integration configuration and field mappings
  name: abm-dev CRM API
  phrasing_intents:
  - id: listCrmIntegrations
    intent: List CRM integrations
    question: Which CRMs are connected to my account?
  - id: createCrmIntegration
    intent: Connect a CRM integration
    question: How do I connect my HubSpot or Salesforce account?
  - id: getCrmIntegration
    intent: Get a CRM integration
    question: What API key is stored for a given CRM integration?
  - id: deleteCrmIntegration
    intent: Disconnect a CRM integration
    question: How do I disconnect a CRM I no longer use?
  - id: testCrmIntegration
    intent: Test CRM integration credentials
    question: Can I check that my HubSpot API key is valid before saving?
  - id: getCrmPlatformHealth
    intent: Check a CRM platform's health
    question: Is the Salesforce platform currently reachable?
  - id: getCrmFieldMappings
    intent: Get field mappings for a CRM platform
    question: Which ABM fields map to which fields in Salesforce?
  phrasing_ops: 7
  slug: abm-dev-crm-api
- baseURL: https://api.abm.dev
  baseurl_source: declared
  description: Core enrichment operations - enrich persons and companies with data from multiple sources
  name: abm-dev Enrichment API
  phrasing_intents:
  - id: createEnrichment
    intent: Submit an enrichment request
    question: How do I enrich a person or company with a new enrichment request?
  - id: listEnrichments
    intent: List enrichment requests
    question: Which enrichment requests have I submitted?
  - id: getEnrichmentStats
    intent: Get enrichment usage statistics
    question: How many enrichment requests have I used?
  - id: getEnrichment
    intent: Get an enrichment request
    question: What is the current state of one enrichment request?
  - id: cancelEnrichment
    intent: Cancel an enrichment request
    question: How do I cancel an enrichment request I no longer need?
  - id: streamEnrichment
    intent: Stream progress of an enrichment request
    question: Can I watch an enrichment request progress in real time?
  - id: approveEnrichment
    intent: Approve an enrichment and write it back to CRM
    question: How do I approve an enrichment so it gets pushed to the CRM?
  - id: getEnrichmentSources
    intent: See where an enrichment's data came from
    question: Which sources did each field in an enrichment come from?
  phrasing_ops: 22
  slug: abm-dev-enrichment-api
- baseURL: https://api.abm.dev
  baseurl_source: declared
  description: Global enrichment settings — source priority, auto-approval, writeback behavior
  name: abm-dev Enrichment Config API
  phrasing_intents:
  - id: getEnrichmentConfig
    intent: Get the organization's enrichment settings
    question: Which enrichment sources does my organization rank highest?
  - id: updateEnrichmentConfig
    intent: Change the organization's enrichment settings
    question: How do I change which enrichment sources are prioritized?
  - id: resetEnrichmentConfig
    intent: Reset enrichment settings to defaults
    question: How do I restore the enrichment configuration to platform defaults?
  phrasing_ops: 3
  slug: abm-dev-enrichment-config-api
- baseURL: https://api.abm.dev
  baseurl_source: declared
  description: Configure which enrichment fields are enabled, required, or mapped to CRM properties
  name: abm-dev Field Configuration API
  phrasing_intents:
  - id: listFieldConfigs
    intent: List field configurations
    question: Which enrichment fields are enabled for my organization?
  - id: updateFieldConfig
    intent: Update a field configuration
    question: How do I change which CRM field a data field maps to?
  - id: resetFieldConfig
    intent: Reset field configurations to defaults
    question: Can I restore every field configuration to the platform defaults?
  phrasing_ops: 3
  slug: abm-dev-field-configuration-api
- baseURL: https://api.abm.dev
  baseurl_source: declared
  conformant_ops: 0
  description: System health monitoring
  name: abm-dev Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check the service is up
    question: Is the ABM.dev service up right now?
  - id: detailedHealthCheck
    intent: Check service health with dependency status
    question: Are the service dependencies up, not just the service itself?
  phrasing_ops: 2
  slug: abm-dev-health-api
- baseURL: https://api.abm.dev
  baseurl_source: declared
  description: Account and workspace management
  name: abm-dev Organization API
  phrasing_intents:
  - id: getCurrentOrganization
    intent: Get the current organization
    question: Which organization is my API key authenticated against?
  - id: signupOrganization
    intent: Provision a new organization for a new user
    question: How does a freshly signed-up user get an organization created?
  - id: listApiKeys
    intent: List API keys for the organization
    question: Which API keys does my organization have?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key with a secret value?
  - id: getApiKey
    intent: Get an API key's metadata
    question: What scopes and expiry does a particular API key have?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  - id: rotateApiKey
    intent: Rotate an API key
    question: How do I replace an API key with a new one while keeping the same name and scopes?
  - id: listWorkspaces
    intent: List workspaces in the organization
    question: Which workspaces exist under my organization?
  phrasing_ops: 9
  slug: abm-dev-organization-api
- baseURL: https://api.abm.dev
  baseurl_source: declared
  description: Find decision-makers at target companies by role — powered by multi-source search and optional enrichment
  name: abm-dev People Finder API
  phrasing_intents:
  - id: createPersonFinderJob
    intent: Find decision-makers at a company
    question: How do I find the VP of Sales at a target company?
  - id: listPersonFinderJobs
    intent: List people-finder jobs
    question: Which people-finder jobs has my organization run?
  - id: getPersonFinderJob
    intent: Get a people-finder job's results
    question: Did my people-finder job finish and what did it find?
  - id: cancelPersonFinderJob
    intent: Cancel a people-finder job
    question: Can I cancel a people-finder job that hasn't finished yet?
  - id: streamPersonFinderJob
    intent: Stream progress of a people-finder job
    question: Can I watch a people-finder job's progress in real time?
  - id: previewPersonFinderList
    intent: Preview a HubSpot list for people-finder jobs
    question: How many companies are in a HubSpot list I want to run people-finder jobs on?
  - id: confirmPersonFinderList
    intent: Queue people-finder jobs from a previewed list
    question: How do I turn a previewed HubSpot list into real people-finder jobs?
  - id: uploadPersonFinderFile
    intent: Upload a file of companies for people-finder jobs
    question: Can I upload an Excel file of company domains to find decision-makers?
  phrasing_ops: 9
  slug: abm-dev-people-finder-api
- baseURL: https://api.abm.dev
  baseurl_source: declared
  description: Subscribe to real-time event notifications for enrichments, campaigns, and system events
  name: abm-dev Webhooks API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions exist in my organization?
  - id: createWebhookSubscription
    intent: Subscribe a URL to events
    question: How do I start receiving webhook events at my own HTTPS endpoint?
  - id: getWebhookSubscription
    intent: Get a webhook subscription
    question: What URL and event types does one webhook subscription use?
  - id: updateWebhookSubscription
    intent: Update a webhook subscription
    question: Can I change the URL of an existing webhook subscription?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop receiving events at a URL for good?
  - id: listWebhookEventTypes
    intent: List webhook event types
    question: Which events can I subscribe to for webhooks?
  phrasing_ops: 6
  slug: abm-dev-webhooks-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/abm-dev/capabilities/abm-dev-capability-edges.yml
  title: abm-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/abm-dev-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://abm.dev/security
- group: agent
  href: https://artifacts.apis.io/abm-dev/agentic-access/abm-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abm-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/abm-dev/rules/abm-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/abm-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/abm-dev/json-ld/abm-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/abm-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/abm-dev/vocabulary/abm-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/abm-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/abm-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/abm-dev/data-model/abm-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/abm-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/abm-dev/authentication/abm-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abm-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/abm-dev/errors/abm-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/abm-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/abm-dev/conformance/abm-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abm-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/abm-dev/llms/abm-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abm-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/abm-dev/well-known/abm-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/abm-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/abm-dev/well-known/abm-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abm-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/abm-dev/hosts/abm-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abm-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/abm-dev/vendors/abm-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abm-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/abm-dev/packages/abm-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/abm-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/abm-dev/packages/abm-dev-packages.yml
  title: ''
  type: Packages
  url: packages/abm-dev-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://abm.dev/sign-up
- group: start
  title: ''
  type: Sandbox
  url: https://abm.dev/dashboard/playground
- group: auth
  href: https://artifacts.apis.io/abm-dev/security/abm-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abm-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/abm-dev/security/abm-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abm-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abm.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://abm.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://abm.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://abm.dev/docs
- group: operate
  title: ''
  type: Support
  url: https://abm.dev/help
- group: company
  title: ''
  type: Blog
  url: https://abm.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/abm-dev-git
- group: commercial
  title: ''
  type: Pricing
  url: https://abm.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abm.dev/privacy
- group: other
  href: https://artifacts.apis.io/abm-dev/privacy/abm-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abm-dev-privacy-policy.yml
created: '2026-10-30'
description: ABM.dev provides an account‑based marketing API designed for AI agents, delivering searchable, enriched B2B person and company data with source citations and confidence scores. The platform offers a single endpoint to search, enrich, and create outreach actions, supporting streaming results via SSE and integrating with tools like LinkedIn, Hunter, Perplexity, and Tavily. Public beta is available with flexible pricing per enrichment. The service aims to automate personalized marketing at scale for marketers, developers, and autonomous agents.
image: https://abm.dev/logo.png
json_schemas:
- name: ApiKeySummary
  property_count: 14
  slug: abm-dev-api-key-summary
- name: CreateApiKeyResponse
  property_count: 8
  slug: abm-dev-create-api-key-response
- name: EnrichmentConfiguration
  property_count: 6
  slug: abm-dev-enrichment-configuration
- name: EnrichmentInput
  property_count: 12
  slug: abm-dev-enrichment-input
- name: EnrichmentResult
  property_count: 8
  slug: abm-dev-enrichment-result
- name: EnrichmentSummary
  property_count: 4
  slug: abm-dev-enrichment-summary
- name: FieldConfig
  property_count: 7
  slug: abm-dev-field-config
- name: PersonFinderCandidate
  property_count: 10
  slug: abm-dev-person-finder-candidate
- name: PersonFinderJob
  property_count: 12
  slug: abm-dev-person-finder-job
- name: SignupOrganizationResponse
  property_count: 8
  slug: abm-dev-signup-organization-response
- name: WebhookSubscription
  property_count: 7
  slug: abm-dev-webhook-subscription
jsonld:
- class_count: 13
  name: Abm Dev Context
  property_count: 85
  slug: abm-dev-context
layout: provider
modified: '2026-10-30'
name: abm-dev
nav: Providers
network: true
overview: 'abm-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Campaigns API, CRM API, Enrichment API, and 6 more. Tagged areas include Account Based Marketing, AI Agents, Data Enrichment, B2B, and Marketing API.


  The abm-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  abm-dev''s developer surface includes authentication, signup flow, sandbox, documentation, API reference, getting-started guide, support, and 25 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: abm-dev API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: abm-dev-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 34.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.5
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 24.9
    discoverability: 83.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/abm-dev/abm-dev-2026-11-03T120142.png
security:
- kind: authentication
  name: abm-dev Authentication
  slug: abm-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: abm-dev Domain Security
  slug: abm-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: abm-dev Vulnerability Disclosure
  slug: abm-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: enrichment
  slug: abm-dev-enrichment
  url: https://artifacts.apis.io/abm-dev/skills/abm-dev-enrichment.md
slug: abm-dev
tags:
- Account Based Marketing
- AI Agents
- Data Enrichment
- B2B
- Marketing API
website: https://abm.dev/
---
