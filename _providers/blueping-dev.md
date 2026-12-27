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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: true
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 79.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: Blueping Agentic Access
  operation_count: 82
  slug: blueping-dev-agentic-access
  summary_line: 82 operations · 44 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://blueping.dev/v1
  baseurl_source: declared
  description: 'Blueping''s REST API gives AI agents their own email inboxes: create an address in one call, wait for verification codes and magic links, read messages, threads and attachments, send, reply, forward an'
  name: Blueping API
  slug: blueping-api
- description: 'Hosted remote MCP server (Streamable HTTP) giving agents the Blueping inbox tools: core tools at /mcp, every tool at /mcp/all and read-only tools at /mcp/readonly. OAuth 2.1 with an RFC 9728 challenge'
  name: Blueping MCP Server
  slug: blueping-mcp
artifact_total: 98
asyncapis:
- description: ''
  name: Blueping Dev Webhooks
  slug: blueping-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/blueping-dev/agentic-access/blueping-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blueping-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/rules/blueping-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/blueping-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/json-ld/blueping-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blueping-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/blueping-dev/vocabulary/blueping-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blueping-dev-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/blueping-dev/cli/blueping-dev-cli.yml
  title: ''
  type: CLI
  url: cli/blueping-dev-cli.yml
- group: build
  href: https://artifacts.apis.io/blueping-dev/packages/blueping-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/blueping-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/blueping-dev/packages/blueping-dev-packages.yml
  title: ''
  type: Packages
  url: packages/blueping-dev-packages.yml
- group: other
  href: https://artifacts.apis.io/blueping-dev/capabilities/blueping-dev-capability-edges.yml
  title: Blueping Business Capability Map
  type: CapabilityMap
  url: capabilities/blueping-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/blueping-dev/plans/blueping-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blueping-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/blueping-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/asyncapi/blueping-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blueping-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/data-model/blueping-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blueping-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/blueping-dev/changelog/blueping-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blueping-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/conventions/blueping-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blueping-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/conventions/blueping-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blueping-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blueping-dev/authentication/blueping-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blueping-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/lifecycle/blueping-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blueping-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/errors/blueping-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blueping-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blueping-dev/conformance/blueping-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blueping-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blueping-dev/llms/blueping-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueping-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/blueping-dev/well-known/blueping-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blueping-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/blueping-dev/well-known/blueping-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blueping-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/blueping-dev/hosts/blueping-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blueping-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/blueping-dev/vendors/blueping-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blueping-dev-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://blueping.dev/trust
- group: operate
  title: ''
  type: Support
  url: https://blueping.dev/support
- group: operate
  title: ''
  type: StatusPage
  url: https://blueping.dev/status
- group: auth
  title: ''
  type: Security
  url: https://blueping.dev/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://blueping.dev/changelog
- group: auth
  href: https://artifacts.apis.io/blueping-dev/security/blueping-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blueping-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blueping-dev/security/blueping-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueping-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueping.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blueping.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blueping.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blueping.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://blueping.dev/signup
- group: docs
  title: ''
  type: Documentation
  url: https://blueping.dev/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://blueping.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://blueping.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://blueping.dev/docs#quickstart
- group: start
  title: ''
  type: Console
  url: https://blueping.dev/try
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blueping-dev
- group: start
  title: ''
  type: Login
  url: https://blueping.dev/login
- group: build
  title: ''
  type: Integrations
  url: https://blueping.dev/integrations
- group: operate
  title: ''
  type: Deprecation
  url: https://blueping.dev/changelog#versioning
- group: other
  title: ''
  type: APIsJSON
  url: https://blueping.dev/apis.json
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://blueping.dev/terms#service-level-on-paid-plans
- group: other
  title: ''
  type: Subprocessors
  url: https://blueping.dev/dpa#annex-3-sub-processors
- group: other
  title: ''
  type: DataResidency
  url: https://blueping.dev/trust#location
- group: operate
  title: ''
  type: IncidentNotification
  url: https://blueping.dev/dpa#personal-data-breaches
- group: other
  title: ''
  type: ExitAssistance
  url: https://blueping.dev/trust#export
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://blueping.dev/privacy#your-rights
- group: other
  title: ''
  type: AgeAssurance
  url: https://blueping.dev/privacy#minors
- group: learn
  title: ''
  type: TrainingDataSummary
  url: https://blueping.dev/trust#training
- group: other
  title: ''
  type: AITransparency
  url: https://blueping.dev/trust#ai-models
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://blueping.dev/privacy#global-privacy-control
- group: other
  title: ''
  type: DataProcessing
  url: https://blueping.dev/dpa
- group: other
  title: ''
  type: SBOM
  url: https://blueping.dev/sbom.json
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blueping-dev/blueping-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blueping-dev/blueping-py
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blueping-dev/blueping-js
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://blueping.dev/.well-known/agent-skills/index.json
created: '2026-12-02'
description: Blueping (blueping.dev) provides email inboxes for AI agents. One API call gives an agent its own address that receives at once; Blueping pulls out verification codes, one-time codes and magic links, checks every sender's authentication and holds suspicious mail, and lets the agent read attachments, send, reply in threads, forward, draft and schedule. It ships an OpenAPI 3.1 REST API, an AsyncAPI 3.0 event contract, a hosted MCP server with OAuth 2.1, npm and PyPI SDKs and a CLI. Plans are priced per agent, with a free tier.
image: https://blueping.dev/og/site.png
json_schemas:
- name: A2AMessageEvent
  property_count: 5
  slug: blueping-dev-A2AMessageEvent
- name: AddressRule
  property_count: 6
  slug: blueping-dev-AddressRule
- name: AddressRuleRequest
  property_count: 3
  slug: blueping-dev-AddressRuleRequest
- name: AdminKey
  property_count: 5
  slug: blueping-dev-AdminKey
- name: AdminKeyCreated
  property_count: 7
  slug: blueping-dev-AdminKeyCreated
- name: AgentClaimed
  property_count: 5
  slug: blueping-dev-AgentClaimed
- name: AgentKey
  property_count: 9
  slug: blueping-dev-AgentKey
- name: AgentKeyCreated
  property_count: 11
  slug: blueping-dev-AgentKeyCreated
- name: AgentSignup
  property_count: 7
  slug: blueping-dev-AgentSignup
- name: ApiKey
  property_count: 9
  slug: blueping-dev-ApiKey
- name: AttachmentText
  property_count: 8
  slug: blueping-dev-AttachmentText
- name: AuditEntry
  property_count: 7
  slug: blueping-dev-AuditEntry
- name: AuditPage
  property_count: 2
  slug: blueping-dev-AuditPage
- name: CalendarEvent
  property_count: 22
  slug: blueping-dev-CalendarEvent
- name: CliPoll
  property_count: 3
  slug: blueping-dev-CliPoll
- name: CliSession
  property_count: 5
  slug: blueping-dev-CliSession
- name: Deliverability
  property_count: 17
  slug: blueping-dev-Deliverability
- name: Delivery
  property_count: 10
  slug: blueping-dev-Delivery
- name: DeliveryList
  property_count: 2
  slug: blueping-dev-DeliveryList
- name: Domain
  property_count: 14
  slug: blueping-dev-Domain
- name: DraftRequest
  property_count: 9
  slug: blueping-dev-DraftRequest
- name: EmailAttachment
  property_count: 7
  slug: blueping-dev-EmailAttachment
- name: EmailDraft
  property_count: 18
  slug: blueping-dev-EmailDraft
- name: EmailForwardRequest
  property_count: 6
  slug: blueping-dev-EmailForwardRequest
- name: EmailMessage
  property_count: 35
  slug: blueping-dev-EmailMessage
- name: EmailMessagePage
  property_count: 5
  slug: blueping-dev-EmailMessagePage
- name: EmailReplyRequest
  property_count: 7
  slug: blueping-dev-EmailReplyRequest
- name: EmailSearchPage
  property_count: 6
  slug: blueping-dev-EmailSearchPage
- name: EmailSendRequest
  property_count: 8
  slug: blueping-dev-EmailSendRequest
- name: EmailSendResult
  property_count: 16
  slug: blueping-dev-EmailSendResult
- name: EmailThread
  property_count: 9
  slug: blueping-dev-EmailThread
- name: EmailThreadWithMessages
  property_count: 13
  slug: blueping-dev-EmailThreadWithMessages
- name: Error
  property_count: 1
  slug: blueping-dev-Error
- name: EventList
  property_count: 5
  slug: blueping-dev-EventList
- name: FeedEvent
  property_count: 5
  slug: blueping-dev-FeedEvent
- name: HeldCount
  property_count: 3
  slug: blueping-dev-HeldCount
- name: Inbox
  property_count: 10
  slug: blueping-dev-Inbox
- name: InboxBatchDeleteResult
  property_count: 6
  slug: blueping-dev-InboxBatchDeleteResult
- name: InboxBatchResult
  property_count: 5
  slug: blueping-dev-InboxBatchResult
- name: InboxDeletion
  property_count: 10
  slug: blueping-dev-InboxDeletion
- name: KeyList
  property_count: 2
  slug: blueping-dev-KeyList
- name: LabelChange
  property_count: 2
  slug: blueping-dev-LabelChange
- name: MailDeliveryEvent
  property_count: 5
  slug: blueping-dev-MailDeliveryEvent
- name: MailDraftEvent
  property_count: 5
  slug: blueping-dev-MailDraftEvent
- name: MailError
  property_count: 1
  slug: blueping-dev-MailError
- name: MailLimits
  property_count: 11
  slug: blueping-dev-MailLimits
- name: MailMessageEvent
  property_count: 5
  slug: blueping-dev-MailMessageEvent
- name: MailSuppressionEvent
  property_count: 5
  slug: blueping-dev-MailSuppressionEvent
- name: Mailbox
  property_count: 2
  slug: blueping-dev-Mailbox
- name: MessageLabels
  property_count: 4
  slug: blueping-dev-MessageLabels
- name: Org
  property_count: 5
  slug: blueping-dev-Org
- name: OrgAgent
  property_count: 8
  slug: blueping-dev-OrgAgent
- name: OrgAgentAgain
  property_count: 4
  slug: blueping-dev-OrgAgentAgain
- name: OrgAgentCreated
  property_count: 6
  slug: blueping-dev-OrgAgentCreated
- name: OrgAgentPage
  property_count: 2
  slug: blueping-dev-OrgAgentPage
- name: OwnerCodeSent
  property_count: 5
  slug: blueping-dev-OwnerCodeSent
- name: ReleasedMessage
  property_count: 8
  slug: blueping-dev-ReleasedMessage
- name: Revoked
  property_count: 2
  slug: blueping-dev-Revoked
- name: RevokedKey
  property_count: 3
  slug: blueping-dev-RevokedKey
- name: Suppression
  property_count: 10
  slug: blueping-dev-Suppression
- name: SuppressionCheck
  property_count: 3
  slug: blueping-dev-SuppressionCheck
- name: SuppressionDeleted
  property_count: 2
  slug: blueping-dev-SuppressionDeleted
- name: SuppressionEventEntry
  property_count: 6
  slug: blueping-dev-SuppressionEventEntry
- name: SuppressionList
  property_count: 2
  slug: blueping-dev-SuppressionList
- name: SuppressionRequest
  property_count: 3
  slug: blueping-dev-SuppressionRequest
- name: TestEvent
  property_count: 5
  slug: blueping-dev-TestEvent
- name: ThreadLabels
  property_count: 4
  slug: blueping-dev-ThreadLabels
- name: Usage
  property_count: 14
  slug: blueping-dev-Usage
- name: VerificationCode
  property_count: 10
  slug: blueping-dev-VerificationCode
- name: Webhook
  property_count: 10
  slug: blueping-dev-Webhook
- name: WebhookEvent
  property_count: 0
  slug: blueping-dev-WebhookEvent
- name: WebhookList
  property_count: 2
  slug: blueping-dev-WebhookList
- name: WebhookTest
  property_count: 2
  slug: blueping-dev-WebhookTest
- name: WebhookWithSecret
  property_count: 11
  slug: blueping-dev-WebhookWithSecret
- name: Deliverability
  property_count: 17
  slug: blueping-dev-deliverability
- name: Domain
  property_count: 14
  slug: blueping-dev-domain
- name: EmailMessage
  property_count: 34
  slug: blueping-dev-email-message
- name: EmailSendResult
  property_count: 16
  slug: blueping-dev-email-send-result
- name: MailLimits
  property_count: 10
  slug: blueping-dev-mail-limits
- name: Blueping Dev Schemas Index
  property_count: 0
  slug: blueping-dev-schemas-index
- name: Usage
  property_count: 14
  slug: blueping-dev-usage
jsonld:
- class_count: 66
  name: Blueping Dev Context
  property_count: 170
  slug: blueping-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at blueping.dev requiring OAuth; 48 tools listed.
  name: Blueping MCP server
  slug: blueping-mcp-server
modified: '2026-12-06'
name: Blueping
nav: Providers
network: true
overview: 'Blueping publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Artificial Intelligence, Inbox, and Software-as-a-Service.


  The Blueping catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Blueping''s developer surface includes CLI, changelog, authentication, support, pricing, signup flow, documentation, and 55 more developer resources.'
plans:
- name: Blueping Plans Pricing
  plan_count: 4
  slug: blueping-dev-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Blueping API Rules
  rule_count: 74
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 14
  slug: blueping-dev-rules
- authorship: unmarked
  effective_rule_count: 91
  extends: []
  name: Blueping — spectral rules
  rule_count: 91
  severity_counts:
    error: 53
    hint: 0
    info: 11
    warn: 27
  slug: blueping-dev-spectral
score:
  band: exemplar
  composite: 84.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.95
      facet: regulatory
      mean: 15.1
      score: 68.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 77.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 84.93
  coverage:
    artifact_dirs: 32
    catalog_earned: 84.7
    catalog_earned_first_party: 30.0
    catalog_gap: 30.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 62.9
    contract_quality: 86.0
    developer_ergonomics: 87.9
    discoverability: 91.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 84.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 68.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Blueping Authentication
  slug: blueping-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Blueping Domain Security
  slug: blueping-dev-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Blueping Vulnerability Disclosure
  slug: blueping-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: blueping-cli
  slug: blueping-cli
- name: blueping-manage-inboxes
  slug: blueping-manage-inboxes
- name: blueping-send-and-reply
  slug: blueping-send-and-reply
- name: blueping-verification-codes
  slug: blueping-verification-codes
- name: blueping
  slug: blueping
slug: blueping-dev
tags:
- Company
- Email
- Artificial Intelligence
- Inbox
- Software-as-a-Service
website: https://blueping.dev
---
