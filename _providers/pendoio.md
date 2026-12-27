---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 4
  name: Pendo.io Agentic Access
  operation_count: 65
  slug: pendoio-agentic-access
  summary_line: 65 operations · 32 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Account API from Pendo.io — 2 operation(s) for account.
  name: Pendo.io Account API
  phrasing_intents:
  - id: getAccountById
    intent: Get an account by ID
    question: How do I look up an account using its account ID?
  - id: getAccountByBase64EncodedId
    intent: Look up an account from its encoded ID
    question: Can I fetch an account record using the base64-encoded ID from a survey response?
  phrasing_ops: 2
  slug: pendoio-account-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Admin API from Pendo.io — 1 operation(s) for admin.
  name: Pendo.io Admin API
  phrasing_intents:
  - id: verifyIntegrationKey
    intent: Check that an integration key is valid
    question: How do I test that my Pendo integration key actually works?
  phrasing_ops: 1
  slug: pendoio-admin-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Aggregation API from Pendo.io — 1 operation(s) for aggregation.
  name: Pendo.io Aggregation API
  phrasing_intents:
  - id: visitors
    intent: Aggregate visitor data
    question: How do I count the number of visitors to my product?
  phrasing_ops: 1
  slug: pendoio-aggregation-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Bulk Deletion (GDPR/CCPA) API from Pendo.io — 4 operation(s) for bulk deletion (gdpr/ccpa).
  name: Pendo.io Bulk Deletion (GDPR/CCPA) API
  phrasing_intents:
  - id: bulkDeleteVisitors
    intent: Bulk delete visitors for GDPR/CCPA
    question: How do I erase a batch of visitors from Pendo for a privacy request?
  - id: bulkDeleteAccounts
    intent: Bulk delete accounts for GDPR/CCPA
    question: Can I bulk delete accounts to comply with a privacy request?
  - id: getAllOutstandingBulkDeletionRequests
    intent: List pending bulk deletion requests
    question: Which bulk deletion requests are still pending?
  - id: getOneBulkDeletionStatus
    intent: Check a bulk deletion request
    question: Has my bulk deletion request finished processing?
  phrasing_ops: 4
  slug: pendoio-bulk-deletion-gdpr-ccpa-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Conversations API from Pendo.io — 1 operation(s) for conversations.
  name: Pendo.io Conversations API
  phrasing_intents:
  - id: sendAConversationEvent
    intent: Send a conversation event
    question: How do I send a conversation event from my app?
  phrasing_ops: 1
  slug: pendoio-conversations-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Data Sync API from Pendo.io — 3 operation(s) for data sync.
  name: Pendo.io Data Sync API
  phrasing_intents:
  - id: rotateCredentialsForGcsDestination
    intent: Rotate Google Cloud Storage credentials
    question: How do I rotate the Google Cloud Storage credentials for my data sync?
  - id: rotateCredentialsForS3Destination
    intent: Rotate Amazon S3 credentials
    question: How do I rotate the Amazon S3 credentials for my data sync?
  - id: rotateCredentialsForAzureDestination
    intent: Rotate Azure Blob Storage credentials
    question: How do I rotate the Azure Blob Storage credentials for my data sync?
  phrasing_ops: 3
  slug: pendoio-data-sync-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Exclude Lists & Servers API from Pendo.io — 5 operation(s) for exclude lists & servers.
  name: Pendo.io Exclude Lists & Servers API
  phrasing_intents:
  - id: getAllExcludedItems
    intent: List excluded items
    question: Which items are on the exclude list?
  - id: getAllExcludedItemsByType
    intent: List excluded items of one type
    question: How do I see only the excluded items of a particular type?
  - id: getAllServers
    intent: List all servers
    question: What servers are configured?
  - id: getServerByName
    intent: Get a server by name
    question: How do I look up a server by its name?
  - id: getServerByFlagName
    intent: Get a server by flag name
    question: How do I find the server that carries a given flag name?
  phrasing_ops: 5
  slug: pendoio-exclude-lists-servers-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Feature API from Pendo.io — 1 operation(s) for feature.
  name: Pendo.io Feature API
  phrasing_intents:
  - id: returnListOfAllFeatures
    intent: List all product features tracked in Engage
    question: Which product features are tracked in my Pendo Engage account?
  phrasing_ops: 1
  slug: pendoio-feature-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Guide API from Pendo.io — 12 operation(s) for guide.
  name: Pendo.io Guide API
  phrasing_intents:
  - id: returnListOfAllGuides
    intent: List all guides
    question: Which guides are published in my product?
  - id: retrieveChangeHistoryForAGuide
    intent: Get a guide's change history
    question: Who changed a guide and when?
  - id: resetGuideSeenForSpecificVisitor
    intent: Reset a guide for one visitor
    question: How do I make a visitor see a guide again?
  - id: resetGuideSeenForSpecificVisitorForAllGuides
    intent: Reset all guides for one visitor
    question: Can I make one visitor see every guide again?
  - id: resetIndividualStagedGuide
    intent: Reset a staged guide
    question: How do I clear a guide that's still in draft?
  - id: resetAllStagedGuides
    intent: Reset all staged guides
    question: Can I clear every guide still in draft?
  - id: exportGuideExperimentResults
    intent: Export guide experiment results
    question: Can I download the results of a guide experiment?
  - id: bulkXliffExport
    intent: Export guide translations as XLIFF
    question: Can I export all guide translations to XLIFF?
  phrasing_ops: 12
  slug: pendoio-guide-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Listen API from Pendo.io — 3 operation(s) for listen.
  name: Pendo.io Listen API
  phrasing_intents:
  - id: getFeedbackOptions
    intent: List feedback options
    question: What feedback options are available for my product?
  - id: createNewFeedback
    intent: Submit a new feedback item
    question: How do I submit a new feedback item from my app?
  - id: deleteFeedback
    intent: Delete a feedback item
    question: Can I delete a feedback item I recorded by mistake?
  - id: updateExistingFeedback
    intent: Update a feedback item
    question: Can I edit a feedback item after it was submitted?
  phrasing_ops: 4
  slug: pendoio-listen-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Metadata API from Pendo.io — 9 operation(s) for metadata.
  name: Pendo.io Metadata API
  phrasing_intents:
  - id: getAMetadataSchema
    intent: Get a metadata schema
    question: What fields are defined in a metadata schema for a given kind?
  - id: getValueOfAMetadataField
    intent: Get a metadata field value
    question: How do I read the value of a custom field for a visitor or account?
  - id: setValueForAnAgentOrCustomField
    intent: Set a metadata field value
    question: How do I set a custom field value for a visitor or account?
  - id: optOutAVisitorOrAccountFromAllGuideDisplay
    intent: Opt a visitor or account out of guides
    question: How do I stop in-app guides from showing to a visitor or account?
  - id: optOutOrDoNotProcessAVisitorOrAccount
    intent: Opt a visitor or account out of processing
    question: How do I stop Pendo from processing a visitor or account?
  - id: setValueForASetOfAgentOrCustomFields
    intent: Set values for a group of agent or custom fields
    question: How do I set values for several agent or custom fields at once?
  - id: createOrUndeleteAnAgentOrCustomField
    intent: Create or undelete an agent or custom field
    question: How do I create a new custom field for users or accounts?
  - id: deleteAnAgentOrCustomField
    intent: Delete a metadata field
    question: How do I delete a custom field from a metadata group?
  phrasing_ops: 10
  slug: pendoio-metadata-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Page API from Pendo.io — 1 operation(s) for page.
  name: Pendo.io Page API
  phrasing_intents:
  - id: returnListOfAllPages
    intent: List pages in the product
    question: Which pages are tracked in my product?
  phrasing_ops: 1
  slug: pendoio-page-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Report API from Pendo.io — 3 operation(s) for report.
  name: Pendo.io Report API
  phrasing_intents:
  - id: returnAListOfPublicReports
    intent: List public reports
    question: Which public reports are available to me?
  - id: returnReportContentsAsArrayOfJsonObjects
    intent: Get a public report as JSON
    question: How do I pull a public report's results as JSON?
  - id: returnReportContentsAsCsv
    intent: Get a public report as CSV
    question: Can I export a public report as CSV?
  phrasing_ops: 3
  slug: pendoio-report-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Segment API from Pendo.io — 10 operation(s) for segment.
  name: Pendo.io Segment API
  phrasing_intents:
  - id: getAllSharedEveryoneSegments
    intent: List all shared segments
    question: Which segments are shared with everyone in my account?
  - id: getSegmentBySegmentid
    intent: Get a segment by ID
    question: How do I look up one segment by its ID?
  - id: startExportOfSegmentVisitors
    intent: Start a segment visitor export
    question: How do I export the visitors in a segment?
  - id: checkSegmentExportStatus
    intent: Check a segment export job
    question: Has my segment visitor export finished?
  - id: retrieveSegmentExportResults
    intent: Download segment export results
    question: Where do I download the exported segment visitors?
  - id: createASegment
    intent: Create a segment
    question: How do I create a new segment?
  - id: getSegmentStatus
    intent: Check a segment's status
    question: Is my segment ready to use?
  - id: updateASegment
    intent: Update a segment
    question: How do I change an existing segment?
  phrasing_ops: 12
  slug: pendoio-segment-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Track API from Pendo.io — 2 operation(s) for track.
  name: Pendo.io Track API
  phrasing_intents:
  - id: sendATrackEvent
    intent: Send a track event
    question: How do I send a custom track event from my product?
  - id: returnAListOfAllTrackTypes
    intent: List track event types
    question: What track event types are defined in my product?
  phrasing_ops: 2
  slug: pendoio-track-api
- baseURL: https://app.pendo.io/api/v1
  baseurl_source: declared
  description: The Visitor API from Pendo.io — 3 operation(s) for visitor.
  name: Pendo.io Visitor API
  phrasing_intents:
  - id: getVisitorById
    intent: Get a visitor by ID
    question: How do I look up a visitor's profile using their visitor ID?
  - id: getVisitorByBase64EncodedId
    intent: Get a visitor by base64 ID
    question: Can I fetch a visitor using their base64-encoded visitor ID?
  - id: getVisitorHistoryForATimePeriod
    intent: Get a visitor's history over a time period
    question: How do I see a visitor's activity history over a given time period?
  phrasing_ops: 3
  slug: pendoio-visitor-api
artifact_total: 43
collections:
- collection_type: open
  name: Pendo Engage Account API
  slug: open-pendoio-account-api
- collection_type: open
  name: Pendo Engage Account Admin API
  slug: open-pendoio-admin-api
- collection_type: open
  name: Pendo Engage Account Aggregation API
  slug: open-pendoio-aggregation-api
- collection_type: open
  name: Pendo Engage Account Bulk Deletion (GDPR/CCPA) API
  slug: open-pendoio-bulk-deletion-gdpr-ccpa-api
- collection_type: open
  name: Pendo Engage Account Conversations API
  slug: open-pendoio-conversations-api
- collection_type: open
  name: Pendo Engage Account Data Sync API
  slug: open-pendoio-data-sync-api
- collection_type: open
  name: Pendo Engage Account Exclude Lists & Servers API
  slug: open-pendoio-exclude-lists-servers-api
- collection_type: open
  name: Pendo Engage Account Feature API
  slug: open-pendoio-feature-api
- collection_type: open
  name: Pendo Engage Account Guide API
  slug: open-pendoio-guide-api
- collection_type: open
  name: Pendo Engage Account Listen API
  slug: open-pendoio-listen-api
- collection_type: open
  name: Pendo Engage Account Metadata API
  slug: open-pendoio-metadata-api
- collection_type: open
  name: Pendo Engage Account Page API
  slug: open-pendoio-page-api
- collection_type: open
  name: Pendo Engage Account Report API
  slug: open-pendoio-report-api
- collection_type: open
  name: Pendo Engage Account Segment API
  slug: open-pendoio-segment-api
- collection_type: open
  name: Pendo Engage Account Track API
  slug: open-pendoio-track-api
- collection_type: open
  name: Pendo Engage Account Visitor API
  slug: open-pendoio-visitor-api
common:
- group: commercial
  href: https://artifacts.apis.io/pendoio/plans/pendoio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pendoio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pendoio/capabilities/pendoio-capability-edges.yml
  title: Pendo.io Business Capability Map
  type: CapabilityMap
  url: capabilities/pendoio-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.pendo.io/
- group: other
  href: https://artifacts.apis.io/pendoio/overlays/pendoio-engage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pendoio-engage-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.pendo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://engageapi.pendo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://engageapi.pendo.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.pendo.io/learn/courses/27/pendo-api-setup-and-endpoints
- group: operate
  title: ''
  type: Support
  url: https://support.pendo.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.pendo.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pendo-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pendo.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.pendo.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pendo.io/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pendo.io/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pendo.io/
- group: build
  title: ''
  type: Postman
  url: https://engageapi.pendo.io/
- group: auth
  href: https://artifacts.apis.io/pendoio/authentication/pendoio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pendoio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pendoio/security/pendoio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pendoio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pendoio/security/pendoio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pendoio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pendoio/security/pendoio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pendoio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pendo.io/trust/
- group: auth
  title: ''
  type: Compliance
  url: https://www.pendo.io/trust/
- group: agent
  href: https://artifacts.apis.io/pendoio/agentic-access/pendoio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pendoio-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/pendoio/packages/pendoio-packages.yml
  title: ''
  type: Packages
  url: packages/pendoio-packages.yml
- group: build
  href: https://artifacts.apis.io/pendoio/packages/pendoio-packages.yml
  title: ''
  type: SDKs
  url: packages/pendoio-packages.yml
- group: agent
  href: https://artifacts.apis.io/pendoio/well-known/pendoio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pendoio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pendoio/mcp/pendoio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pendoio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pendoio/llms/pendoio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pendoio-llms.txt
- group: design
  href: https://artifacts.apis.io/pendoio/conformance/pendoio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pendoio-conformance.yml
- group: design
  href: https://artifacts.apis.io/pendoio/lifecycle/pendoio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pendoio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pendoio/changelog/pendoio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pendoio-changelog.yml
- group: design
  href: https://artifacts.apis.io/pendoio/data-model/pendoio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pendoio-data-model.yml
- group: design
  href: https://artifacts.apis.io/pendoio/conventions/pendoio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pendoio-conventions.yml
- group: design
  href: https://artifacts.apis.io/pendoio/errors/pendoio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pendoio-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/pendoio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pendoio/terms/pendoio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pendoio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pendoio/privacy/pendoio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pendoio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pendoio/compliance/pendoio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pendoio-compliance.yml
- group: other
  href: https://artifacts.apis.io/pendoio/eligibility/pendoio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pendoio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pendoio/ai-preferences/pendoio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pendoio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pendoio/data-license/pendoio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pendoio-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pendo-io/Product-Loop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pendo-io/novus-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pendo-io/claude-pendo-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pendo-io/salesforce-pendo-agent-analytics
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pendo-io/cursor-pendo-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pendo-io/gemini-pendo-extension
created: '2026-07-17'
description: Pendo is a product-experience and product-analytics platform that helps software teams understand and guide how users engage with their applications. Its Engage API provides programmatic access to the pages, features, guides, visitors, accounts, segments, reports, and metadata collected by the Pendo agent, plus a MongoDB-like Aggregation API for running structured queries over product-usage events. The API authenticates with a per-subscription integration key sent in the x-pendo-integration-key header (OAuth 2.0 is additionally published via RFC 8414 authorization-server metadata), and includes GDPR/CCPA bulk-deletion, segment management, in-app guide targeting, and cloud Data Sync export. Pendo was surfaced as a portfolio company of Battery Ventures.
finops:
- has_sources: true
  method: derived
  name: Pendo.io Finops
  primary_unit: ''
  service_category: ''
  slug: pendoio-finops
  template: true
image: https://www.pendo.io/favicon.ico
layout: provider
modified: '2026-07-20'
name: Pendo.io
nav: Providers
network: true
overview: 'Pendo.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Admin API, Aggregation API, and 13 more. Tagged areas include Company, Product Analytics, Product Experience, Digital Adoption, and User Analytics.


  The Pendo.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Pendo.io''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Pendo.io Plans Pricing
  plan_count: 7
  slug: pendoio-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Pendo.io API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: pendoio-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.13
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pendoio/pendoio-2026-08-17T081153.png
security:
- kind: authentication
  name: Pendo.io Authentication
  slug: pendoio-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Pendo.io Domain Security
  slug: pendoio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pendo.io Vulnerability Disclosure
  slug: pendoio-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Pendo.io Trust Center
  slug: pendoio-trust-center
  summary_line: SOC 2, HIPAA, TX-RAMP
skill_count: 3
skills:
- name: Erase visitor data for GDPR/CCPA
  slug: pendoio-gdpr-erasure
  url: https://artifacts.apis.io/pendoio/skills/pendoio-gdpr-erasure.md
- name: Query product analytics with the Aggregation API
  slug: pendoio-run-aggregation
  url: https://artifacts.apis.io/pendoio/skills/pendoio-run-aggregation.md
- name: Build a segment and target an in-app guide
  slug: pendoio-segment-and-target-guide
  url: https://artifacts.apis.io/pendoio/skills/pendoio-segment-and-target-guide.md
slug: pendoio
tags:
- Company
- Product Analytics
- Product Experience
- Digital Adoption
- User Analytics
- In-App Guidance
- Customer Feedback
- Software-as-a-Service
website: https://www.pendo.io/
---
