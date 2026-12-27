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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Dun & Bradstreet Agentic Access
  operation_count: 14
  slug: dun-and-bradstreet-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- description: Dun & Bradstreet's remote Model Context Protocol server for D&B Risk Analytics, exposing KYC/KYB onboarding, entity resolution, sanctions and adverse-media screening, alert triage and risk decision do
  name: D&B Risk Analytics MCP Server
  slug: db-risk-analytics-mcp-server
- description: The Identity Resolution surface of D&B Direct+ matches an input business record — name, address, phone, email, registration number — to a single authoritative D-U-N-S Number. The API returns ranked ca
  name: D&B Direct+ Identity Resolution API
  slug: direct-plus-identity-resolution
- description: The Search surface of D&B Direct+ lets applications find businesses, principals, and related entities using flexible criteria such as company name, address, registration number, beneficial owner, or c
  name: D&B Direct+ Search API
  slug: direct-plus-search
- description: The Enrich surface returns standardized "data blocks" for a given D-U-N-S Number. Blocks group attributes by domain — Company Information, Principals & Contacts, Hierarchy & Connections, Financial Str
  name: D&B Direct+ Enrich (Data Blocks) API
  slug: direct-plus-enrich
- description: 'Multi-Process combines Identity Resolution and Enrich into a single request: the caller submits a candidate input record plus a set of desired data blocks, D&B resolves the input to a D-U-N-S Number a'
  name: D&B Direct+ Multi-Process API
  slug: direct-plus-multi-process
- description: The Data File (Batch) surface lets customers submit large input files and receive matched, enriched output files asynchronously. The workflow is upload → process → poll status → download — suitable fo
  name: D&B Direct+ Data File (Batch) API
  slug: direct-plus-data-file
- description: The Monitoring surface lets customers register a portfolio of D-U-N-S Numbers and subscribe to change events. When D&B detects an update to a monitored attribute — address, ownership, financials, risk
  name: D&B Direct+ Monitoring API
  slug: direct-plus-monitoring
- description: 'The Research surface lets customers retrieve historical responses Direct+ has previously returned, supporting audit, dispute, and reconciliation use cases where the application needs to see the exact '
  name: D&B Direct+ Research API
  slug: direct-plus-research
- baseURL: https://plus.dnb.com
  baseurl_source: declared
  description: OAuth 2.0 token issuance for Direct+.
  name: Dun & Bradstreet Authentication API
  phrasing_intents:
  - id: generateAccessToken
    intent: Get a bearer access token for Direct+
    question: How do I get a bearer token to call the Direct+ API?
  phrasing_ops: 1
  slug: dun-and-bradstreet-authentication-api
- baseURL: https://plus.dnb.com
  baseurl_source: declared
  description: Asynchronous batch file submission, status, and download.
  name: Dun & Bradstreet Data File API
  phrasing_intents:
  - id: submitBatchFile
    intent: Submit a batch file for matching and enrichment
    question: How do I upload a batch of company records to be matched and enriched?
  - id: getBatchFileStatus
    intent: Check the status of a batch file
    question: Has my submitted batch file finished processing yet?
  - id: downloadBatchFileResults
    intent: Download the results of a batch file
    question: Where do I download the matched and enriched output after a batch completes?
  phrasing_ops: 3
  slug: dun-and-bradstreet-data-file-api
- baseURL: https://plus.dnb.com
  baseurl_source: declared
  description: Retrieve Data Blocks for a known D-U-N-S Number.
  name: Dun & Bradstreet Enrich API
  phrasing_intents:
  - id: getDataBlocksByDuns
    intent: Get company data blocks for a D-U-N-S
    question: Can I pull the company information, principals and financial strength blocks for a D-U-N-S?
  phrasing_ops: 1
  slug: dun-and-bradstreet-enrich-api
- baseURL: https://plus.dnb.com
  baseurl_source: declared
  description: Match an input record to a D-U-N-S Number.
  name: Dun & Bradstreet Identity Resolution API
  phrasing_intents:
  - id: cleanseMatch
    intent: Match a business record to a D-U-N-S Number
    question: How do I find the D-U-N-S Number for a company from its name and address?
  phrasing_ops: 1
  slug: dun-and-bradstreet-identity-resolution-api
- baseURL: https://plus.dnb.com
  baseurl_source: declared
  description: Subscribe to and consume change notifications on a portfolio.
  name: Dun & Bradstreet Monitoring API
  phrasing_intents:
  - id: createMonitoringRegistration
    intent: Register D-U-N-S Numbers for change monitoring
    question: How do I get notified when a company's data changes?
  - id: addDunsToRegistration
    intent: Add D-U-N-S Numbers to a monitoring registration
    question: How do I add more companies to an existing monitoring registration?
  - id: removeDunsFromRegistration
    intent: Remove D-U-N-S Numbers from a monitoring registration
    question: How do I stop monitoring a company without deleting the registration?
  - id: pullMonitoringNotifications
    intent: Pull change notifications for a monitoring registration
    question: What changed on the companies I'm monitoring?
  phrasing_ops: 4
  slug: dun-and-bradstreet-monitoring-api
- baseURL: https://plus.dnb.com
  baseurl_source: declared
  description: Combined match plus enrich in a single call.
  name: Dun & Bradstreet Multi-Process API
  phrasing_intents:
  - id: multiProcessMatchAndEnrich
    intent: Match and enrich a company in one call
    question: Can I resolve a company name and get its data blocks back in one request?
  phrasing_ops: 1
  slug: dun-and-bradstreet-multi-process-api
- baseURL: https://plus.dnb.com
  baseurl_source: declared
  description: Retrieve historical responses for audit and reconciliation.
  name: Dun & Bradstreet Research API
  phrasing_intents:
  - id: getAuditRecord
    intent: Get a historical response for a D-U-N-S Number
    question: How do I pull a historical Direct+ response for a D-U-N-S Number?
  phrasing_ops: 1
  slug: dun-and-bradstreet-research-api
- baseURL: https://plus.dnb.com
  baseurl_source: declared
  description: Find companies, principals, and related entities.
  name: Dun & Bradstreet Search API
  phrasing_intents:
  - id: searchCompaniesByCriteria
    intent: Find companies by name or address
    question: How do I find a company by its name or address in a given country?
  - id: searchContacts
    intent: Find named principals or executives
    question: How do I find a company executive or beneficial owner by name?
  phrasing_ops: 2
  slug: dun-and-bradstreet-search-api
arazzos:
- description: Obtain a Direct+ token, resolve a candidate record to a D-U-N-S Number, and pull its company information block.
  name: D&B Authenticate And Match Company
  slug: dun-and-bradstreet-authenticate-and-match-company-workflow
- description: Submit a batch input file, poll until processing completes, then download the matched and enriched results.
  name: D&B Batch Match And Enrich File
  slug: dun-and-bradstreet-batch-match-enrich-file-workflow
- description: Resolve a candidate to a D-U-N-S Number and branch to enrichment only when an acceptable match is found.
  name: D&B Cleanse Match And Enrich
  slug: dun-and-bradstreet-cleanse-match-and-enrich-workflow
- description: Find a principal or contact, then enrich the organization they are associated with.
  name: D&B Contact Search And Enrich
  slug: dun-and-bradstreet-contact-search-and-enrich-workflow
- description: Browse companies by free-form criteria, then enrich the first candidate's Data Blocks.
  name: D&B Criteria Search And Get Company
  slug: dun-and-bradstreet-criteria-search-and-get-company-workflow
- description: Match a candidate, remove its D-U-N-S Number from a monitoring registration, and confirm remaining notifications.
  name: D&B Manage Portfolio Membership
  slug: dun-and-bradstreet-manage-portfolio-membership-workflow
- description: Resolve a candidate to a D-U-N-S Number, then retrieve a historical Direct+ response for audit and reconciliation.
  name: D&B Match And Audit History
  slug: dun-and-bradstreet-match-and-audit-history-workflow
- description: Resolve a candidate to a D-U-N-S Number, create a monitoring registration, and add the D-U-N-S Number to its portfolio.
  name: D&B Match And Monitor Company
  slug: dun-and-bradstreet-match-and-monitor-company-workflow
- description: Obtain a token, then resolve and enrich a candidate record in a single multiProcess call.
  name: D&B Match Plus Enrich
  slug: dun-and-bradstreet-match-plus-enrich-workflow
- description: Create a monitoring registration, enroll a portfolio of D-U-N-S Numbers, and pull pending change notifications.
  name: D&B Register And Pull Notifications
  slug: dun-and-bradstreet-register-and-pull-notifications-workflow
artifact_total: 98
asyncapis:
- description: ''
  name: Dun And Bradstreet Status Webhooks
  slug: dun-and-bradstreet-status-webhooks
collections:
- collection_type: postman
  name: D&B Direct+ API
  slug: postman-dnb-direct-plus-openapi-original
- collection_type: open
  name: D&B Direct+ Authentication API
  slug: open-dun-and-bradstreet-authentication-api
- collection_type: open
  name: D&B Direct+ Authentication Data File API
  slug: open-dun-and-bradstreet-data-file-api
- collection_type: open
  name: D&B Direct+ Authentication Enrich API
  slug: open-dun-and-bradstreet-enrich-api
- collection_type: open
  name: D&B Direct+ Authentication Identity Resolution API
  slug: open-dun-and-bradstreet-identity-resolution-api
- collection_type: open
  name: D&B Direct+ Authentication Monitoring API
  slug: open-dun-and-bradstreet-monitoring-api
- collection_type: open
  name: D&B Direct+ Authentication Multi-Process API
  slug: open-dun-and-bradstreet-multi-process-api
- collection_type: open
  name: D&B Direct+ Authentication Research API
  slug: open-dun-and-bradstreet-research-api
- collection_type: open
  name: D&B Direct+ Authentication Search API
  slug: open-dun-and-bradstreet-search-api
common:
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/capabilities/dun-and-bradstreet-capability-edges.yml
  title: Dun & Bradstreet Business Capability Map
  type: CapabilityMap
  url: capabilities/dun-and-bradstreet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/mcp/dun-and-bradstreet-mcp.yml
  title: D&B Risk Analytics + Commercial Graph MCP servers
  type: MCPServer
  url: mcp/dun-and-bradstreet-mcp.yml
- group: build
  href: https://artifacts.apis.io/dun-and-bradstreet/mcp/dun-and-bradstreet-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dun-and-bradstreet-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/well-known/dun-and-bradstreet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dun-and-bradstreet-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/llms/dun-and-bradstreet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dun-and-bradstreet-llms.txt
- group: auth
  href: https://artifacts.apis.io/dun-and-bradstreet/scopes/dun-and-bradstreet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dun-and-bradstreet-scopes.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/conventions/dun-and-bradstreet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dun-and-bradstreet-conventions.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/errors/dun-and-bradstreet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dun-and-bradstreet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/data-model/dun-and-bradstreet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dun-and-bradstreet-data-model.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/lifecycle/dun-and-bradstreet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dun-and-bradstreet-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dnb.com/
- group: operate
  href: https://artifacts.apis.io/dun-and-bradstreet/changelog/dun-and-bradstreet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dun-and-bradstreet-changelog.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/asyncapi/dun-and-bradstreet-status-webhooks.yml
  title: D&B Operational Status webhooks
  type: Webhooks
  url: asyncapi/dun-and-bradstreet-status-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/conformance/dun-and-bradstreet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dun-and-bradstreet-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.dnb.com/en-us/utilities/our-security.html
- group: auth
  title: ''
  type: Security
  url: https://www.dnb.com/en-us/utilities/our-security.html
- group: auth
  href: https://artifacts.apis.io/dun-and-bradstreet/security/dun-and-bradstreet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dun-and-bradstreet-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/dun-and-bradstreet/packages/dun-and-bradstreet-packages.yml
  title: ''
  type: Packages
  url: packages/dun-and-bradstreet-packages.yml
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/skills/_index.yml
  title: D&B Direct+ Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/skills/dun-and-bradstreet-resolve-and-enrich-company.md
  title: Resolve a company to a D-U-N-S Number and enrich it
  type: AgentSkill
  url: skills/dun-and-bradstreet-resolve-and-enrich-company.md
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/skills/dun-and-bradstreet-monitor-a-portfolio.md
  title: Monitor a portfolio of companies for change
  type: AgentSkill
  url: skills/dun-and-bradstreet-monitor-a-portfolio.md
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/skills/dun-and-bradstreet-batch-match-and-enrich.md
  title: Batch match and enrich a file of companies
  type: AgentSkill
  url: skills/dun-and-bradstreet-batch-match-and-enrich.md
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/skills/dun-and-bradstreet-search-and-audit.md
  title: Search for companies and contacts, and replay a past response
  type: AgentSkill
  url: skills/dun-and-bradstreet-search-and-audit.md
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/overlays/dun-and-bradstreet-authentication-api-overlay.yaml
  title: D&B Authentication Api Overlay
  type: Overlay
  url: overlays/dun-and-bradstreet-authentication-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/overlays/dun-and-bradstreet-data-file-api-overlay.yaml
  title: D&B Data File Api Overlay
  type: Overlay
  url: overlays/dun-and-bradstreet-data-file-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/overlays/dun-and-bradstreet-enrich-api-overlay.yaml
  title: D&B Enrich Api Overlay
  type: Overlay
  url: overlays/dun-and-bradstreet-enrich-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/overlays/dun-and-bradstreet-identity-resolution-api-overlay.yaml
  title: D&B Identity Resolution Api Overlay
  type: Overlay
  url: overlays/dun-and-bradstreet-identity-resolution-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/overlays/dun-and-bradstreet-monitoring-api-overlay.yaml
  title: D&B Monitoring Api Overlay
  type: Overlay
  url: overlays/dun-and-bradstreet-monitoring-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/overlays/dun-and-bradstreet-multi-process-api-overlay.yaml
  title: D&B Multi Process Api Overlay
  type: Overlay
  url: overlays/dun-and-bradstreet-multi-process-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/overlays/dun-and-bradstreet-research-api-overlay.yaml
  title: D&B Research Api Overlay
  type: Overlay
  url: overlays/dun-and-bradstreet-research-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/overlays/dun-and-bradstreet-search-api-overlay.yaml
  title: D&B Search Api Overlay
  type: Overlay
  url: overlays/dun-and-bradstreet-search-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/dun-and-bradstreet/security/dun-and-bradstreet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dun-and-bradstreet-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/dun-and-bradstreet/agentic-access/dun-and-bradstreet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dun-and-bradstreet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dun-and-bradstreet/security/dun-and-bradstreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dun-and-bradstreet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dun-and-bradstreet/authentication/dun-and-bradstreet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dun-and-bradstreet-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dun-bradstreet/overview
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-authenticate-and-match-company-workflow.yml
  title: D&B Authenticate And Match Company
  type: Arazzo
  url: arazzo/dun-and-bradstreet-authenticate-and-match-company-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-batch-match-enrich-file-workflow.yml
  title: D&B Batch Match And Enrich File
  type: Arazzo
  url: arazzo/dun-and-bradstreet-batch-match-enrich-file-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-cleanse-match-and-enrich-workflow.yml
  title: D&B Cleanse Match And Enrich
  type: Arazzo
  url: arazzo/dun-and-bradstreet-cleanse-match-and-enrich-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-contact-search-and-enrich-workflow.yml
  title: D&B Contact Search And Enrich
  type: Arazzo
  url: arazzo/dun-and-bradstreet-contact-search-and-enrich-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-criteria-search-and-get-company-workflow.yml
  title: D&B Criteria Search And Get Company
  type: Arazzo
  url: arazzo/dun-and-bradstreet-criteria-search-and-get-company-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-manage-portfolio-membership-workflow.yml
  title: D&B Manage Portfolio Membership
  type: Arazzo
  url: arazzo/dun-and-bradstreet-manage-portfolio-membership-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-match-and-audit-history-workflow.yml
  title: D&B Match And Audit History
  type: Arazzo
  url: arazzo/dun-and-bradstreet-match-and-audit-history-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-match-and-monitor-company-workflow.yml
  title: D&B Match And Monitor Company
  type: Arazzo
  url: arazzo/dun-and-bradstreet-match-and-monitor-company-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-match-plus-enrich-workflow.yml
  title: D&B Match Plus Enrich
  type: Arazzo
  url: arazzo/dun-and-bradstreet-match-plus-enrich-workflow.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/arazzo/dun-and-bradstreet-register-and-pull-notifications-workflow.yml
  title: D&B Register And Pull Notifications
  type: Arazzo
  url: arazzo/dun-and-bradstreet-register-and-pull-notifications-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.dnb.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://directplus.documentation.dnb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://directplus.documentation.dnb.com/
- group: docs
  title: ''
  type: APIReference
  url: https://directplus.documentation.dnb.com/html/pages/APIList.html
- group: start
  title: ''
  type: GettingStarted
  url: https://directplus.documentation.dnb.com/html/pages/UsingAPIs.html
- group: auth
  title: ''
  type: Authentication
  url: https://directplus.documentation.dnb.com/html/guides/Authentication.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://directplus.documentation.dnb.com/html/resources/ChangeHistory.html
- group: start
  title: ''
  type: SignUp
  url: https://directplus.documentation.dnb.com/registration/register
- group: start
  title: ''
  type: Login
  url: https://directplus.documentation.dnb.com/home
- group: operate
  title: ''
  type: Support
  url: https://service.dnb.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dnb.com/en-us/utilities/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dnb.com/en-us/why-dnb/data-transparency/personal-data.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.dnb.com/en-us/utilities/our-security.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dun-&-bradstreet
- group: other
  title: ''
  type: X
  url: https://twitter.com/DunBradstreet
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/DunandBradstreet
- group: company
  title: ''
  type: Blog
  url: https://www.dnb.com/perspectives.html
- group: commercial
  href: https://artifacts.apis.io/dun-and-bradstreet/plans/dun-and-bradstreet-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/dun-and-bradstreet-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/dun-and-bradstreet/plans/dun-and-bradstreet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dun-and-bradstreet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dun-and-bradstreet/rate-limits/dun-and-bradstreet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dun-and-bradstreet-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/rules/dnb-direct-plus-rules.yml
  title: ''
  type: SpectralRules
  url: rules/dnb-direct-plus-rules.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/vocabulary/dun-and-bradstreet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dun-and-bradstreet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dun-and-bradstreet/json-ld/dun-and-bradstreet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dun-and-bradstreet-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/dun-and-bradstreet/finops/dun-and-bradstreet-finops.yml
  title: ''
  type: FinOps
  url: finops/dun-and-bradstreet-finops.yml
- group: commercial
  href: https://artifacts.apis.io/dun-and-bradstreet/terms/dun-and-bradstreet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dun-and-bradstreet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/privacy/dun-and-bradstreet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dun-and-bradstreet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/compliance/dun-and-bradstreet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dun-and-bradstreet-compliance.yml
- group: other
  href: https://artifacts.apis.io/dun-and-bradstreet/eligibility/dun-and-bradstreet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dun-and-bradstreet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dun-and-bradstreet/data-license/dun-and-bradstreet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dun-and-bradstreet-data-license.yml
created: '2026-05-23'
description: Dun & Bradstreet is a leading global provider of business decisioning data and analytics, anchored by the D-U-N-S Number — a unique nine-digit identifier assigned to more than 500 million businesses worldwide. Founded in 1841 as The Mercantile Agency in New York City and now headquartered in Jacksonville, Florida, D&B operates the D&B Data Cloud, a master commercial database used by enterprises and governments for credit, risk, supply, master data, sales, marketing, compliance, and third-party due diligence. Its primary developer surface is D&B Direct+, a RESTful API platform that lets customers match, enrich, monitor, and stream company data programmatically using OAuth 2.0 access tokens. D&B was taken private by Clearlake Capital in August 2025 for approximately $7.7 billion (including debt).
examples:
- key_count: 2
  name: Dnb Direct Plus Add Duns To Registration Example
  slug: dnb-direct-plus-add-duns-to-registration-example
- key_count: 2
  name: Dnb Direct Plus Cleanse Match Example
  slug: dnb-direct-plus-cleanse-match-example
- key_count: 2
  name: Dnb Direct Plus Create Monitoring Registration Example
  slug: dnb-direct-plus-create-monitoring-registration-example
- key_count: 2
  name: Dnb Direct Plus Download Batch File Results Example
  slug: dnb-direct-plus-download-batch-file-results-example
- key_count: 2
  name: Dnb Direct Plus Generate Access Token Example
  slug: dnb-direct-plus-generate-access-token-example
- key_count: 2
  name: Dnb Direct Plus Get Audit Record Example
  slug: dnb-direct-plus-get-audit-record-example
- key_count: 2
  name: Dnb Direct Plus Get Batch File Status Example
  slug: dnb-direct-plus-get-batch-file-status-example
- key_count: 2
  name: Dnb Direct Plus Get Data Blocks By Duns Example
  slug: dnb-direct-plus-get-data-blocks-by-duns-example
- key_count: 2
  name: Dnb Direct Plus Multi Process Match And Enrich Example
  slug: dnb-direct-plus-multi-process-match-and-enrich-example
- key_count: 2
  name: Dnb Direct Plus Pull Monitoring Notifications Example
  slug: dnb-direct-plus-pull-monitoring-notifications-example
- key_count: 2
  name: Dnb Direct Plus Remove Duns From Registration Example
  slug: dnb-direct-plus-remove-duns-from-registration-example
- key_count: 2
  name: Dnb Direct Plus Search Companies By Criteria Example
  slug: dnb-direct-plus-search-companies-by-criteria-example
- key_count: 2
  name: Dnb Direct Plus Search Contacts Example
  slug: dnb-direct-plus-search-contacts-example
- key_count: 2
  name: Dnb Direct Plus Submit Batch File Example
  slug: dnb-direct-plus-submit-batch-file-example
features:
- description: Every business in the D&B Data Cloud carries a unique nine-digit D-U-N-S Number that acts as a persistent, globally recognized enterprise identifier.
  name: D-U-N-S Number Identity
- description: More than 500 million company records spanning legal entities, branches, subsidiaries, contacts, and beneficial owners across virtually every country.
  name: Data Cloud Coverage
- description: Versioned, domain-grouped attribute bundles (Company, Financials, Hierarchy, Risk, Compliance, ESG, Beneficial Ownership) that callers opt into per request.
  name: Data Blocks
- description: Multi-Process combines Identity Resolution and Enrich, eliminating a round-trip for onboarding and CRM-augment workflows.
  name: Match + Enrich in One Call
- description: Direct+ offers REST synchronous calls, Data File asynchronous batch processing, and Monitoring change-notification streams over the same data substrate.
  name: Synchronous + Batch + Streaming
- description: Corporate hierarchies — parent, headquarters, ultimate domestic parent, ultimate global parent, branches — are exposed as first-class relationships rather than denormalized fields.
  name: Hierarchy and Linkage
- description: Enrich includes UBO, sanctions, watchlist, and PEP screening data to support KYB, AML, and third-party risk management programs.
  name: Beneficial Ownership and Compliance
- description: Authentication is standard OAuth 2.0 client-credentials grant; bearer tokens are scoped per Direct+ subscription.
  name: OAuth 2.0 Client Credentials
finops:
- has_sources: true
  method: derived
  name: Dun & Bradstreet Finops
  primary_unit: ''
  service_category: ''
  slug: dun-and-bradstreet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dun-and-bradstreet.png
integrations:
- description: D&B Hoovers and D&B Direct+ data flow into Salesforce CRM via D&B's managed packages and AppExchange listings.
  name: Salesforce
- description: Direct+ enrichment plugs into Dynamics 365 Sales and Customer Insights to augment accounts and contacts.
  name: Microsoft Dynamics 365
- description: D&B's master-data integrations enrich SAP S/4HANA and SAP Ariba supplier records with D-U-N-S Numbers and Data Blocks.
  name: SAP
- description: Direct+ data feeds Oracle ERP, EPM, and Procurement Cloud master data pipelines.
  name: Oracle
- description: D&B publishes data products on the Snowflake Marketplace so customers can query Data Cloud attributes directly in their warehouse.
  name: Snowflake Marketplace
- description: D&B firmographics enrich Adobe Real-Time CDP profiles for B2B personalization.
  name: Adobe Real-Time CDP
- description: Connectors push D&B Hoovers / Direct+ company data into HubSpot CRM properties.
  name: HubSpot
json_schemas:
- name: DnB Direct+ Match Candidate
  property_count: 3
  slug: dnb-direct-plus-match-candidate
- name: DnB Direct+ Monitoring Notification
  property_count: 6
  slug: dnb-direct-plus-monitoring-notification
- name: DnB Direct+ Organization
  property_count: 13
  slug: dnb-direct-plus-organization
json_structures:
- name: Dnb Direct Plus Organization Structure
  property_count: 0
  slug: dnb-direct-plus-organization-structure
jsonld:
- class_count: 1
  name: Dun And Bradstreet Context
  property_count: 23
  slug: dun-and-bradstreet-context
layout: provider
mcp_servers:
- description: Dun & Bradstreet ships production Model Context Protocol servers as part of the D&B.AI suite. Two distinct servers were confirmed. The D&B Risk Analytics server is a remote, OAuth-protected Streamable
  name: Dun & Bradstreet MCP Server
  slug: dun-and-bradstreet-mcp-yml
modified: '2026-08-13'
name: Dun & Bradstreet
nav: Providers
network: true
overview: 'Dun & Bradstreet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authentication API, Data File API, Enrich API, and 13 more. Tagged areas include Business Data, Company Data, D-U-N-S Number, Credit, and Risk Management.


  The Dun & Bradstreet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Dun & Bradstreet''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, support, and 68 more developer resources.'
plans:
- name: Dun & Bradstreet Plans Pricing
  plan_count: 2
  slug: dun-and-bradstreet-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Dun & Bradstreet Rate Limits
  slug: dun-and-bradstreet-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Dun & Bradstreet — dnb direct plus rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: dnb-direct-plus-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dun & Bradstreet — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dun-and-bradstreet-jsonschema-spectral-rules
scopes:
- name: Dun & Bradstreet Scopes
  scope_count: 6
  slug: dun-and-bradstreet-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.7
  coverage:
    artifact_dirs: 44
    catalog_earned: 71.0
    catalog_earned_first_party: 8.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 45.5
    contract_quality: 73.1
    developer_ergonomics: 23.8
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dun-and-bradstreet/dun-and-bradstreet-2026-06-20T180319.png
security:
- kind: authentication
  name: Dun & Bradstreet Authentication
  slug: dun-and-bradstreet-authentication
  summary_line: http/oauth2/apiKey · 4 schemes
- kind: domain-security
  name: Dun & Bradstreet Domain Security
  slug: dun-and-bradstreet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dun & Bradstreet Vulnerability Disclosure
  slug: dun-and-bradstreet-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Dun & Bradstreet Trust Center
  slug: dun-and-bradstreet-trust-center
  summary_line: SOC 2 Type 2, SOC 3, ISO/IEC 27001:2022, ISO/IEC 27701, ISO 22301, PCI DSS, SIG, HIPAA, GDPR
skill_count: 4
skills:
- name: Batch match and enrich a file of companies
  slug: dun-and-bradstreet-batch-match-and-enrich
  url: https://artifacts.apis.io/dun-and-bradstreet/skills/dun-and-bradstreet-batch-match-and-enrich.md
- name: Monitor a portfolio of companies for change
  slug: dun-and-bradstreet-monitor-a-portfolio
  url: https://artifacts.apis.io/dun-and-bradstreet/skills/dun-and-bradstreet-monitor-a-portfolio.md
- name: Resolve a company to a D-U-N-S Number and enrich it
  slug: dun-and-bradstreet-resolve-and-enrich-company
  url: https://artifacts.apis.io/dun-and-bradstreet/skills/dun-and-bradstreet-resolve-and-enrich-company.md
- name: Search for companies and contacts, and replay a past response
  slug: dun-and-bradstreet-search-and-audit
  url: https://artifacts.apis.io/dun-and-bradstreet/skills/dun-and-bradstreet-search-and-audit.md
slug: dun-and-bradstreet
solutions:
- description: Credit risk, accounts-receivable, trade payment, and collections solutions powered by Direct+ financial and risk blocks.
  name: Finance & Credit
- description: D&B Hoovers, Audience Targeting, and Connect for Salesforce build on Direct+ firmographics and contacts.
  name: Sales & Marketing
- description: D&B Risk Analytics, Beneficial Ownership, and Compliance Center combine enrichment and monitoring for vendor risk programs.
  name: Third-Party Risk & Compliance
- description: D&B Optimizer and master-data services use Direct+ to clean, deduplicate, and continuously synchronize enterprise customer and supplier records.
  name: Master Data
- description: Supplier intelligence, ESG, diversity, and supply-chain risk analytics combine Direct+ data blocks with D&B portfolio monitoring.
  name: Supply
tags:
- Business Data
- Company Data
- D-U-N-S Number
- Credit
- Risk Management
- Master Data
- Data Enrichment
- Identity Resolution
- Compliance
- Supply Chain
- Sales Intelligence
- Monitoring
use_cases:
- description: Resolve a prospective customer's name and address to a D-U-N-S Number, then enrich with financial, ownership, and compliance data before extending credit or signing a contract.
  name: Customer Onboarding (KYB)
- description: Use Multi-Process and Monitoring to keep an internal supplier master synchronized with D&B's authoritative company records, automatically flagging mergers, dissolutions, address changes, and ownership shifts.
  name: Supplier Master Data Management
- description: Combine Enrich blocks for compliance, beneficial ownership, ESG, and financial stress to score third parties continuously against a policy.
  name: Third-Party Risk Management
- description: Retrieve PAYDEX scores, financial-strength indicators, and trade payment history to automate credit limit decisions in lending and B2B trade.
  name: Credit Decisioning
- description: Search and Enrich power lead scoring, total-addressable-market modeling, and account-based marketing by attaching firmographic data to CRM records.
  name: Sales and Marketing Intelligence
- description: Use compliance and beneficial-ownership blocks to satisfy AML, KYB, and sanctions-screening obligations.
  name: Compliance and Sanctions Screening
- description: The D-U-N-S Number remains widely used as a registration identifier for procurement, grants, and supplier qualification programs.
  name: Government and Grants Eligibility
website: https://www.dnb.com/
---
