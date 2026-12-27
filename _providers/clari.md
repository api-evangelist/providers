---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Clari Agentic Access
  operation_count: 35
  slug: clari-agentic-access
  summary_line: 35 operations · 17 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Clari''s first-party remote Model Context Protocol server. It exposes live Clari + Salesloft revenue context — accounts, deals, people, calls and conversation intelligence, cadences and activity, team '
  name: Clari MCP Server
  slug: clari-mcp-server
- baseURL: https://api.clari.com/v4
  baseurl_source: declared
  description: The Activity API API from Clari — 1 operation(s) for activity api.
  name: Clari Activity API
  phrasing_intents:
  - id: postExportActivity
    intent: Export meeting and email activity
    question: How do I export my sales team's emails and meetings from Clari?
  phrasing_ops: 1
  slug: clari-activity-api-api
- baseURL: https://api.clari.com/v4
  baseurl_source: declared
  description: The Administrative API API from Clari — 1 operation(s) for administrative api.
  name: Clari Administrative API
  phrasing_intents:
  - id: limits
    intent: View API limits and quota usage
    question: How much of my API quota have I used this month?
  phrasing_ops: 1
  slug: clari-administrative-api-api
- baseURL: https://api.clari.com/v4
  baseurl_source: declared
  description: The Audit API API from Clari — 2 operation(s) for audit api.
  name: Clari Audit API
  phrasing_intents:
  - id: exportAuditEvents
    intent: Export audit events as a JSON file
    question: How do I export the audit trail as a JSON file?
  - id: listAuditEvents
    intent: List audit events
    question: Who changed what in the CRM and when?
  phrasing_ops: 2
  slug: clari-audit-api-api
- baseURL: https://api.clari.com/v4
  baseurl_source: declared
  description: The Bulk Export Framework API from Clari — 3 operation(s) for bulk export framework.
  name: Clari Bulk Export Framework API
  phrasing_intents:
  - id: jobStatus
    intent: Check the status of a bulk export job
    question: Has my bulk export finished yet?
  - id: updateJob
    intent: Cancel a running bulk export job
    question: How do I stop a bulk export that's still running?
  - id: externalExportDownload
    intent: Download the results of a finished export
    question: Where do I download the file from a bulk export that's done?
  - id: externalFcwExport
    intent: List all exports a user started
    question: Which bulk exports has a particular user kicked off?
  phrasing_ops: 4
  slug: clari-bulk-export-framework-api
- baseURL: https://api.clari.com/v4
  baseurl_source: declared
  description: The Bulk Ingest Job Status API API from Clari — 1 operation(s) for bulk ingest job status api.
  name: Clari Bulk Ingest Job Status API
  phrasing_intents:
  - id: ingestJobStatus
    intent: Check a bulk data upload job
    question: Has my bulk account upload finished?
  phrasing_ops: 1
  slug: clari-bulk-ingest-job-status-api-api
- baseURL: https://api.clari.com/v4
  baseurl_source: declared
  description: The Forecast API API from Clari — 1 operation(s) for forecast api.
  name: Clari Forecast API
  phrasing_intents:
  - id: externalFcwExport
    intent: Export forecast tab data
    question: How do I export a Clari forecast tab to a file?
  phrasing_ops: 1
  slug: clari-forecast-api-api
- baseURL: https://api.clari.com/v4
  baseurl_source: declared
  description: The Ingestion API API from Clari — 3 operation(s) for ingestion api.
  name: Clari Ingestion API
  phrasing_intents:
  - id: ingestBulk
    intent: Bulk upload field extensions to an entity
    question: How do I bulk load field extensions and sub-objects into Clari?
  - id: ingestIncremental
    intent: Incrementally update an entity
    question: How do I sync small, frequent updates to accounts or opportunities?
  - id: ingestAddPicklist
    intent: Add values to a picklist field
    question: How do I add new values to a picklist field?
  - id: ingestGetPicklist
    intent: Get picklist values for an entity field
    question: What values are in a picklist field on an account or opportunity?
  phrasing_ops: 4
  slug: clari-ingestion-api-api
- baseURL: https://api.clari.com/v4
  baseurl_source: declared
  description: The Opportunity API API from Clari — 1 operation(s) for opportunity api.
  name: Clari Opportunity API
  phrasing_intents:
  - id: externalOpportunityResource
    intent: Get opportunity data
    question: How do I pull opportunity data for a deal?
  phrasing_ops: 1
  slug: clari-opportunity-api-api
- baseURL: https://rest-api.copilot.clari.com
  baseurl_source: declared
  description: Accounts in CRM
  name: Clari Account API
  phrasing_intents:
  - id: postCreateAccount
    intent: Create a company account
    question: How do I add a new company to the Copilot system?
  - id: getGetAccount
    intent: Get a company account
    question: What details are stored for a company in Copilot?
  - id: putUpdateAccount
    intent: Update a company account
    question: How do I change a company's address or website?
  - id: deleteDeleteAccount
    intent: Delete a company account
    question: How do I remove a company account?
  phrasing_ops: 4
  slug: clari-account-api
- baseURL: https://rest-api.copilot.clari.com
  baseurl_source: declared
  description: Calls in Copilot
  name: Clari Call API
  phrasing_intents:
  - id: getCalls
    intent: List calls
    question: How do I list calls from a specific source?
  - id: getCallDetails
    intent: Get a call's details
    question: How do I get the details of one call?
  - id: postCreateCall
    intent: Create a call from a recording
    question: How do I import a recorded call into Copilot?
  phrasing_ops: 3
  slug: clari-call-api
- baseURL: https://rest-api.copilot.clari.com
  baseurl_source: declared
  description: Contacts in CRM
  name: Clari Contact API
  phrasing_intents:
  - id: postCreateContact
    intent: Create a contact in Copilot
    question: How do I add a new contact from my CRM into Copilot?
  - id: getGetContact
    intent: Get a contact by source ID
    question: How do I look up a contact's details using the ID from my CRM?
  - id: putUpdateContact
    intent: Update a contact's details
    question: How do I change a contact's job title or emails?
  - id: deleteDeleteContact
    intent: Delete a contact
    question: How do I delete a contact from Copilot?
  phrasing_ops: 4
  slug: clari-contact-api
- baseURL: https://rest-api.copilot.clari.com
  baseurl_source: declared
  description: Deals in CRM
  name: Clari Deal API
  phrasing_intents:
  - id: postCreateDeal
    intent: Create a deal in Copilot
    question: How do I add a new deal from my CRM into Copilot?
  - id: getGetDeal
    intent: Get a deal by its source ID
    question: What stage and close date does a deal have in Copilot?
  - id: putUpdateDeal
    intent: Update a deal in Copilot
    question: How do I move an existing deal to a new stage?
  - id: deleteDeleteDeal
    intent: Delete a deal from Copilot
    question: How do I delete a deal from Copilot?
  phrasing_ops: 4
  slug: clari-deal-api
- baseURL: https://rest-api.copilot.clari.com
  baseurl_source: declared
  description: Scorecards in Copilot
  name: Clari Scorecard API
  phrasing_intents:
  - id: getScorecard
    intent: List scorecards for calls
    question: How do I see the scorecards assigned to a rep or scorer?
  - id: getScorecardTemplate
    intent: List scorecard templates
    question: What scorecard templates are available for creating scorecards?
  phrasing_ops: 2
  slug: clari-scorecard-api
- baseURL: https://rest-api.copilot.clari.com
  baseurl_source: declared
  description: Topics in Copilot
  name: Clari Topics API
  phrasing_intents:
  - id: getTopics
    intent: List keyword topics
    question: What keyword topics are set up in Clari?
  - id: getV2Topics
    intent: List topics with a modified-time filter
    question: Which topics were changed recently?
  phrasing_ops: 2
  slug: clari-topics-api
- baseURL: https://rest-api.copilot.clari.com
  baseurl_source: declared
  description: Users in Copilot
  name: Clari User API
  phrasing_intents:
  - id: getUsers
    intent: List users in the Copilot system
    question: Who are the users in our Copilot system?
  phrasing_ops: 1
  slug: clari-user-api
artifact_total: 48
collections:
- collection_type: open
  name: Clari API Reference Activity API API
  slug: open-clari-activity-api-api
- collection_type: open
  name: Clari API Reference Activity API Administrative API API
  slug: open-clari-administrative-api-api
- collection_type: open
  name: Clari API Reference Activity API Audit API API
  slug: open-clari-audit-api-api
- collection_type: open
  name: Clari API Reference Activity API Bulk Export Framework API
  slug: open-clari-bulk-export-framework-api
- collection_type: open
  name: Clari API Reference Activity API Bulk Ingest Job Status API API
  slug: open-clari-bulk-ingest-job-status-api-api
- collection_type: open
  name: rest-api
  slug: open-clari-copilot-api
- collection_type: open
  name: Clari API Reference Activity API Export API
  slug: open-clari-export-api
- collection_type: open
  name: Clari API Reference Activity API Forecast API API
  slug: open-clari-forecast-api-api
- collection_type: open
  name: Clari API Reference Activity API Ingestion API API
  slug: open-clari-ingestion-api-api
- collection_type: open
  name: Clari API Reference Activity API Opportunity API API
  slug: open-clari-opportunity-api-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/clari/overview
- group: other
  href: https://artifacts.apis.io/clari/capabilities/clari-capability-edges.yml
  title: Clari Business Capability Map
  type: CapabilityMap
  url: capabilities/clari-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/clari/overlays/clari-export-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clari-export-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/clari/overlays/clari-copilot-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clari-copilot-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clari/skills/clari-copilot-call-intelligence.md
  title: ''
  type: AgentSkill
  url: skills/clari-copilot-call-intelligence.md
- group: agent
  href: https://artifacts.apis.io/clari/skills/clari-copilot-crm-sync.md
  title: ''
  type: AgentSkill
  url: skills/clari-copilot-crm-sync.md
- group: agent
  href: https://artifacts.apis.io/clari/agentic-access/clari-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clari-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clari/security/clari-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clari-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clari/security/clari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clari-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/clari/authentication/clari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clari-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.clari.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clari.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/clari
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clari
- group: company
  title: ''
  type: Blog
  url: https://www.clari.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clari.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://clari.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://x.com/clarihq
- group: commercial
  href: https://artifacts.apis.io/clari/plans/clari-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clari-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clari/rate-limits/clari-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clari-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clari/finops/clari-finops.yml
  title: ''
  type: FinOps
  url: finops/clari-finops.yml
- group: design
  href: https://artifacts.apis.io/clari/vocabulary/clari-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clari-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clari/mcp/clari-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clari-mcp.yml
- group: build
  href: https://artifacts.apis.io/clari/mcp/clari-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clari-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/clari/scopes/clari-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clari-scopes.yml
- group: agent
  href: https://artifacts.apis.io/clari/well-known/clari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clari-well-known.yml
- group: design
  href: https://artifacts.apis.io/clari/conventions/clari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clari-conventions.yml
- group: design
  href: https://artifacts.apis.io/clari/errors/clari-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clari-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clari/lifecycle/clari-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clari-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/clari/changelog/clari-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clari-changelog.yml
- group: design
  href: https://artifacts.apis.io/clari/conformance/clari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clari-conformance.yml
- group: auth
  href: https://artifacts.apis.io/clari/security/clari-trust-center.yml
  title: ''
  type: Compliance
  url: security/clari-trust-center.yml
- group: design
  href: https://artifacts.apis.io/clari/data-model/clari-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clari-data-model.yml
- group: build
  href: https://artifacts.apis.io/clari/packages/clari-packages.yml
  title: ''
  type: Packages
  url: packages/clari-packages.yml
- group: agent
  href: https://artifacts.apis.io/clari/llms/clari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clari-llms.txt
- group: agent
  href: https://artifacts.apis.io/clari/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clari.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.clari.com/documentation/external_spec
- group: start
  title: ''
  type: GettingStarted
  url: https://community.clari.com/product-q-a-6/how-to-use-copilot-apis-2258
- group: operate
  title: ''
  type: Support
  url: https://clari.my.site.com/customer/s/get-support
- group: operate
  title: ''
  type: Community
  url: https://community.clari.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clari.com/privacy/
- group: auth
  href: https://artifacts.apis.io/clari/security/clari-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/clari-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clari/security/clari-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clari-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.clari.com/security/
- group: auth
  title: ''
  type: SecurityAddendum
  url: https://www.clari.com/security-addendum/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@clarihq
- group: company
  title: ''
  type: Careers
  url: https://www.clari.com/careers/
- group: company
  title: ''
  type: Press
  url: https://www.clari.com/press/
- group: design
  href: https://artifacts.apis.io/clari/json-ld/clari-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/clari-context.jsonld
- group: company
  href: https://artifacts.apis.io/clari/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: other
  href: https://artifacts.apis.io/clari/privacy/clari-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clari-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clari/compliance/clari-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clari-compliance.yml
created: '2026-06-13'
description: Clari is an enterprise revenue orchestration platform that publishes three machine surfaces. The Clari Revenue API v5 (api.clari.com/v4) is an asynchronous, job-based export and ingest surface — queue a forecast, activity or audit export, poll until the job reads DONE, then download the results — plus a partner Ingestion API for pushing third-party data into Clari accounts and opportunities. The Clari Copilot REST API (rest-api.copilot.clari.com) is a synchronous conversation-intelligence and CRM surface covering calls, transcripts, AI summaries, action items, competitor sentiment, coaching scorecards, and CRUD over accounts, contacts and deals keyed on the customer's own CRM id. Clari also runs a first-party remote MCP server at mcp.clari.com/mcp, OAuth protected via Okta and listed natively in the Claude connector directory, which exposes live Clari + Salesloft revenue context to AI agents. Both HTTP APIs authenticate with header API keys, support no idempotency keys, and
  return no rate-limit headers.
examples:
- key_count: 3
  name: Clari Activity Export Example
  slug: clari-activity-export-example
- key_count: 3
  name: Clari Forecast Export Example
  slug: clari-forecast-export-example
- key_count: 3
  name: Clari Job Status Example
  slug: clari-job-status-example
finops:
- has_sources: true
  method: derived
  name: Clari Finops
  primary_unit: ''
  service_category: ''
  slug: clari-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clari.png
json_schemas:
- name: ClariExportJob
  property_count: 7
  slug: clari-export-job
- name: ClariForecastExportRequest
  property_count: 6
  slug: clari-forecast-export-request
- name: ClariIngestionRequest
  property_count: 1
  slug: clari-ingestion-request
jsonld:
- class_count: 28
  name: Clari Context
  property_count: 6
  slug: clari-context
layout: provider
mcp_servers:
- description: Clari ships a first-party remote MCP server that exposes live Clari + Salesloft revenue context — accounts, deals, calls, cadences and (rolling out through late summer 2026) Clari forecasting, deal in
  name: Clari MCP Server
  slug: clari-mcp-server
modified: '2026-09-16'
name: Clari
nav: Providers
network: true
overview: 'Clari publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Activity API, Administrative API, Audit API, and 13 more. Tagged areas include Revenue Operations, Forecasting, Pipeline Management, Sales Intelligence, and Activity Intelligence.


  The Clari catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clari''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, API reference, getting-started guide, and 46 more developer resources.'
plans:
- name: Clari Plans Pricing
  plan_count: 0
  slug: clari-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: Clari Rate Limits
  slug: clari-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Clari — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: clari-jsonschema-spectral-rules
scopes:
- name: Clari Scopes
  scope_count: 7
  slug: clari-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.64
  coverage:
    artifact_dirs: 39
    catalog_earned: 73.8
    catalog_earned_first_party: 12.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 28.0
    contract_quality: 74.7
    developer_ergonomics: 47.1
    discoverability: 70.0
    operational_transparency: 71.4
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 46.7
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clari/clari-2026-06-20T174439.png
security:
- kind: authentication
  name: Clari Authentication
  slug: clari-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Clari Domain Security
  slug: clari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clari Vulnerability Disclosure
  slug: clari-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Clari Trust Center
  slug: clari-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, SOC 2 Type II, CSA, ADA, GDPR
skill_count: 4
skills:
- name: clari-copilot-call-intelligence
  slug: clari-copilot-call-intelligence
  url: https://artifacts.apis.io/clari/skills/clari-copilot-call-intelligence.md
- name: clari-copilot-crm-sync
  slug: clari-copilot-crm-sync
  url: https://artifacts.apis.io/clari/skills/clari-copilot-crm-sync.md
- name: clari-export-forecast
  slug: clari-export-forecast
  url: https://artifacts.apis.io/clari/skills/clari-export-forecast.md
- name: clari-ingest-partner-data
  slug: clari-ingest-partner-data
  url: https://artifacts.apis.io/clari/skills/clari-ingest-partner-data.md
slug: clari
tags:
- Revenue Operations
- Forecasting
- Pipeline Management
- Sales Intelligence
- Activity Intelligence
- Deal Insights
- CRM
- Conversation Intelligence
- B2B
- Enterprise
- MCP
- Agents
- Sales Engagement
- Bulk Export
- Data Ingestion
website: https://www.clari.com/
---
