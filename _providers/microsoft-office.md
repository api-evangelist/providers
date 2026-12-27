---
access_model:
  confidence: high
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
  - scopes
  - security
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Microsoft Office Agentic Access
  operation_count: 15
  slug: microsoft-office-agentic-access
  summary_line: 15 operations · 4 acting
api_count: 10
apis:
- description: API for interacting with Microsoft Word documents, including reading, writing, and formatting content.
  name: Word API
  slug: word-api
- description: API for working with Excel workbooks, worksheets, ranges, charts, and tables.
  name: Excel API
  slug: excel-api
- description: API for creating and manipulating PowerPoint presentations, slides, and content.
  name: PowerPoint API
  slug: powerpoint-api
- description: API for accessing and managing email, calendar, contacts, and tasks in Outlook.
  name: Outlook Mail API
  slug: outlook-mail-api
- description: API for accessing files and folders stored in OneDrive and SharePoint.
  name: OneDrive API
  slug: onedrive-api
- description: API for integrating with Microsoft Teams, including messaging, channels, and collaboration features.
  name: Teams API
  slug: teams-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Drive API from Microsoft Office — 4 operation(s) for drive.
  name: Microsoft Office Drive API
  phrasing_intents:
  - id: getMyDrive
    intent: Get my OneDrive
    question: How do I find the root of my OneDrive?
  - id: listMyDriveRootChildren
    intent: List items in my OneDrive root
    question: Which files and folders are in the root of my OneDrive?
  - id: getMyDriveItem
    intent: Get a file or folder in my OneDrive
    question: How do I look up a file or folder in my OneDrive by ID?
  - id: downloadMyDriveItemContent
    intent: Download a file from my OneDrive
    question: How do I download the content of a file in my OneDrive?
  - id: uploadMyDriveItemContent
    intent: Replace a file's content in my OneDrive
    question: How do I overwrite the content of a file in my OneDrive?
  phrasing_ops: 5
  slug: microsoft-office-drive-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Mail API from Microsoft Office — 4 operation(s) for mail.
  name: Microsoft Office Mail API
  phrasing_intents:
  - id: listMyMessages
    intent: List my signed-in user's messages
    question: How do I see all the emails in my inbox?
  - id: getMyMessage
    intent: Get one of my messages
    question: How do I read a single email by its id?
  - id: sendMyMail
    intent: Send an email as the signed-in user
    question: How do I send an email from my own account?
  - id: listMyMailFolders
    intent: List my mail folders
    question: What mail folders do I have in Outlook?
  phrasing_ops: 4
  slug: microsoft-office-mail-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Teams API from Microsoft Office — 4 operation(s) for teams.
  name: Microsoft Office Teams API
  phrasing_intents:
  - id: listMyJoinedTeams
    intent: List Teams I belong to
    question: Which Teams am I a member of?
  - id: getTeam
    intent: Get a Team by ID
    question: How do I look up a team's details from its ID?
  - id: listTeamChannels
    intent: List channels in a team
    question: What channels exist in a team?
  - id: createTeamChannel
    intent: Create a channel in a team
    question: How do I add a new channel to a team?
  - id: listChannelMessages
    intent: List messages in a team channel
    question: What messages have been sent in a team channel?
  - id: sendChannelMessage
    intent: Send a message to a team channel
    question: How do I post a message into a team channel?
  phrasing_ops: 6
  slug: microsoft-office-teams-api
- description: JavaScript API for building add-ins for Word, Excel, PowerPoint, and Outlook.
  name: Office Add-ins API
  slug: office-add-ins-api
arazzos:
- description: Resolve the user's drive, browse the root, inspect an item, and download its content.
  name: Microsoft Office Discover and Download a OneDrive File
  slug: microsoft-office-drive-file-discovery-download-workflow
- description: Find a file in the drive root, confirm its metadata, and post it to a Teams channel.
  name: Microsoft Office Announce a New OneDrive File in a Teams Channel
  slug: microsoft-office-drive-file-to-teams-notification-workflow
- description: Read a file's metadata, back up its current bytes, upload new content, and read the item back.
  name: Microsoft Office Update a OneDrive File and Verify the Write
  slug: microsoft-office-drive-file-update-roundtrip-workflow
- description: Enumerate mail folders, page a filtered message list, and read one message in full.
  name: Microsoft Office Inventory Mail Folders and Export Messages
  slug: microsoft-office-mail-folder-message-export-workflow
- description: Match an inbox message against a filter, read it in full, and raise it as a Teams channel alert.
  name: Microsoft Office Escalate an Inbox Message to a Teams Channel
  slug: microsoft-office-mail-to-teams-alert-workflow
- description: List filtered inbox messages, read the top match in full, and send a reply.
  name: Microsoft Office Triage Inbox Messages and Respond
  slug: microsoft-office-mail-triage-and-respond-workflow
- description: Walk the user's joined teams, enumerate a team's channels, and pull a channel's recent messages.
  name: Microsoft Office Build a Teams Channel Message Digest
  slug: microsoft-office-teams-channel-message-digest-workflow
- description: Resolve a joined team, check for an existing channel, create it when missing, and post a kickoff message.
  name: Microsoft Office Provision a Teams Channel and Announce It
  slug: microsoft-office-teams-channel-provisioning-workflow
artifact_total: 41
collections:
- collection_type: open
  name: Microsoft Graph API (Office 365 subset) Drive API
  slug: open-microsoft-office-drive-api
- collection_type: open
  name: Microsoft Graph API (Office 365 subset) Drive Mail API
  slug: open-microsoft-office-mail-api
- collection_type: open
  name: Microsoft Graph API (Office 365 subset) Drive Teams API
  slug: open-microsoft-office-teams-api
- collection_type: open
  name: Microsoft Graph API (Office 365 subset)
  slug: open-microsoft-office
common:
- group: design
  href: https://artifacts.apis.io/microsoft-office/rules/microsoft-office-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-office-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/json-ld/microsoft-office-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-office-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-office/vocabulary/microsoft-office-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-office-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support#deprecation
- group: other
  href: https://artifacts.apis.io/microsoft-office/hosts/microsoft-office-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-office-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-office/vendors/microsoft-office-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-office-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/microsoft-office/plans/microsoft-office-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-office-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-office/rate-limits/microsoft-office-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-office-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-office/finops/microsoft-office-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-office-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-office/agentic-access/microsoft-office-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-office-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/microsoft-office/packages/microsoft-office-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-office-packages.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-office/well-known/microsoft-office-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-office-well-known.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-office/mcp/microsoft-office-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-office-mcp.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-office/llms/microsoft-office-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-office-llms.txt
- group: other
  href: https://artifacts.apis.io/microsoft-office/overlays/microsoft-office-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-office-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/microsoft-office/conformance/microsoft-office-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-office-conformance.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/errors/microsoft-office-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-office-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/lifecycle/microsoft-office-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-office-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/conventions/microsoft-office-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-office-conventions.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-office/changelog/microsoft-office-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-office-changelog.yml
- group: build
  href: https://artifacts.apis.io/microsoft-office/cli/microsoft-office-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-office-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/components/microsoft-office-components.yml
  title: ''
  type: Components
  url: components/microsoft-office-components.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/data-model/microsoft-office-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-office-data-model.yml
- group: start
  href: https://artifacts.apis.io/microsoft-office/sandbox/microsoft-office-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/microsoft-office-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office/security/microsoft-office-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-office-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office/security/microsoft-office-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-office-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office/security/microsoft-office-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-office-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office/authentication/microsoft-office-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-office-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-office/scopes/microsoft-office-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-office-scopes.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/arazzo/microsoft-office-mail-triage-and-respond-workflow.yml
  title: Microsoft Office Triage Inbox Messages and Respond
  type: Arazzo
  url: arazzo/microsoft-office-mail-triage-and-respond-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/arazzo/microsoft-office-mail-folder-message-export-workflow.yml
  title: Microsoft Office Inventory Mail Folders and Export Messages
  type: Arazzo
  url: arazzo/microsoft-office-mail-folder-message-export-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/arazzo/microsoft-office-mail-to-teams-alert-workflow.yml
  title: Microsoft Office Escalate an Inbox Message to a Teams Channel
  type: Arazzo
  url: arazzo/microsoft-office-mail-to-teams-alert-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/arazzo/microsoft-office-drive-file-discovery-download-workflow.yml
  title: Microsoft Office Discover and Download a OneDrive File
  type: Arazzo
  url: arazzo/microsoft-office-drive-file-discovery-download-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/arazzo/microsoft-office-drive-file-update-roundtrip-workflow.yml
  title: Microsoft Office Update a OneDrive File and Verify the Write
  type: Arazzo
  url: arazzo/microsoft-office-drive-file-update-roundtrip-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/arazzo/microsoft-office-drive-file-to-teams-notification-workflow.yml
  title: Microsoft Office Announce a New OneDrive File in a Teams Channel
  type: Arazzo
  url: arazzo/microsoft-office-drive-file-to-teams-notification-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/arazzo/microsoft-office-teams-channel-provisioning-workflow.yml
  title: Microsoft Office Provision a Teams Channel and Announce It
  type: Arazzo
  url: arazzo/microsoft-office-teams-channel-provisioning-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-office/arazzo/microsoft-office-teams-channel-message-digest-workflow.yml
  title: Microsoft Office Build a Teams Channel Message Digest
  type: Arazzo
  url: arazzo/microsoft-office-teams-channel-message-digest-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoft-365
- group: start
  title: ''
  type: Portal
  url: https://developer.microsoft.com/en-us/microsoft-365
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-365
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/office/dev/add-ins/
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/active-directory/develop/
- group: company
  title: ''
  type: Blog
  url: https://developer.microsoft.com/en-us/microsoft-365/blogs/
- group: operate
  title: ''
  type: Support
  url: https://learn.microsoft.com/en-us/answers/products/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dev.microsoft.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OfficeDev
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-office/terms/microsoft-office-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-office-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-office/privacy/microsoft-office-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-office-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-office/deprecation/microsoft-office-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-office-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-office/compliance/microsoft-office-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-office-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-office/eligibility/microsoft-office-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-office-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-office/ai-preferences/microsoft-office-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-office-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-office/data-license/microsoft-office-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-office-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officedev/microsoft-365-agents-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/officedev/microsoft-365-agents-toolkit-samples
created: '2024-01-01'
description: A collection of APIs for Microsoft Office applications and services, providing programmatic access to Word, Excel, PowerPoint, Outlook, OneDrive, and Teams through Microsoft Graph and Office JavaScript APIs.
finops:
- has_sources: true
  method: derived
  name: Microsoft Office Finops
  primary_unit: user
  service_category: ''
  slug: microsoft-office-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-office.png
json_schemas:
- name: DriveItemCollection
  property_count: 1
  slug: microsoft-office-drive-item-collection
- name: DriveItem
  property_count: 7
  slug: microsoft-office-drive-item
- name: Drive
  property_count: 4
  slug: microsoft-office-drive
- name: MessageCollection
  property_count: 2
  slug: microsoft-office-message-collection
- name: Message
  property_count: 6
  slug: microsoft-office-message
- name: SendMailRequest
  property_count: 2
  slug: microsoft-office-send-mail-request
jsonld:
- class_count: 6
  name: Microsoft Office Context
  property_count: 18
  slug: microsoft-office-context
layout: provider
mcp_servers:
- description: Microsoft ships an official Model Context Protocol server for Microsoft Graph (the API surface behind this Office 365 collection). "Microsoft MCP Server for Enterprise" is a read-only, RAG-assisted se
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
modified: '2026-06-20'
name: Microsoft Office
nav: Providers
network: true
overview: 'Microsoft Office is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Drive API, Mail API, Teams API, and 7 more. Tagged areas include Collaboration, Documents, Microsoft, Office, and Productivity.


  The Microsoft Office catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Office''s developer surface includes getting-started guide, changelog, CLI, sandbox, authentication, developer portal, documentation, and 55 more developer resources.'
plans:
- name: Microsoft Office Plans Pricing
  plan_count: 13
  slug: microsoft-office-plans-pricing
- name: Microsoft Office Price Estimates
  plan_count: 0
  slug: microsoft-office-price-estimates
random_paper: 7
rate_limits:
- limit_count: 5
  name: Microsoft Office Rate Limits
  slug: microsoft-office-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Microsoft Office API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: microsoft-office-rules
scopes:
- name: Microsoft Office Scopes
  scope_count: 16
  slug: microsoft-office-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.24
  coverage:
    artifact_dirs: 46
    catalog_earned: 83.8
    catalog_earned_first_party: 12.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 85.3
    discoverability: 81.7
    operational_transparency: 54.8
  previous_composite: 74.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-office/microsoft-office-2026-06-20T185511.png
security:
- kind: authentication
  name: Microsoft Office Authentication
  slug: microsoft-office-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Office Domain Security
  slug: microsoft-office-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Office Vulnerability Disclosure
  slug: microsoft-office-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Office Trust Center
  slug: microsoft-office-trust-center
  summary_line: SOC 1, SOC 2, SOC 3, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, ISO/IEC 22301, FedRAMP High, HIPAA / HITECH, PCI DSS, GDPR, CSA STAR, FIPS 140-2
slug: microsoft-office
tags:
- Collaboration
- Documents
- Microsoft
- Office
- Productivity
- Microsoft Office
website: https://www.microsoft.com/en-us/microsoft-365
---
