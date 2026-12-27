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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: politicalcomms-com Agentic Access
  operation_count: 61
  slug: politicalcomms-com-agentic-access
  summary_line: 61 operations · 22 acting
api_count: 1
apis:
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: List 10DLC campaigns (carrier registrations) across your organization hierarchy.
  name: politicalcomms-com 10DLC Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List text message campaigns
    question: Which text message campaigns have I created?
  - id: getCampaignThroughput
    intent: Check a campaign's carrier sending limits
    question: How much of today's T-Mobile daily cap is left for my campaign?
  phrasing_ops: 2
  slug: politicalcomms-com-10dlc-campaigns-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Message statistics and delivery performance.
  name: politicalcomms-com Analytics API
  phrasing_intents:
  - id: getMessageStats
    intent: Get message delivery stats for a date range
    question: How many messages were delivered in a given week?
  phrasing_ops: 1
  slug: politicalcomms-com-analytics-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Usage and billing data across your organization.
  name: politicalcomms-com Billing API
  phrasing_intents:
  - id: getLedgerUsage
    intent: Get usage charges for a date range
    question: How much has my organization been charged over a date range?
  - id: getLedgerUsageByInitiator
    intent: See who charged what in a date range
    question: Which organizations initiated charges in a date range?
  phrasing_ops: 2
  slug: politicalcomms-com-billing-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: List brands across your organization hierarchy.
  name: politicalcomms-com Brands API
  phrasing_intents:
  - id: listBrands
    intent: List brands
    question: Which brands are set up on Political Comms?
  phrasing_ops: 1
  slug: politicalcomms-com-brands-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: List, import, and analyze contact lists.
  name: politicalcomms-com Contact Lists API
  phrasing_intents:
  - id: listContactLists
    intent: List contact lists
    question: Which contact lists do I have in my account?
  - id: getContactList
    intent: Get a contact list
    question: What's the import progress and phone-type analysis of a contact list?
  - id: deleteContactList
    intent: Delete a contact list
    question: How do I permanently remove a contact list?
  - id: importContactList
    intent: Import a contact list from a URL
    question: How do I import a CSV of phone numbers into a contact list?
  - id: analyzeContactList
    intent: Analyze a contact list's phone types
    question: How do I find out which numbers in a list are mobile, landline or VoIP?
  - id: downloadContactList
    intent: Download a contact list as CSV
    question: Can I download the original phone numbers or the analyzed CSV?
  phrasing_ops: 6
  slug: politicalcomms-com-contact-lists-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Read inbound threads and reply inside them from the same number. Conversations are created by project sends; the API never starts one.
  name: politicalcomms-com Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List conversations with inbound messages
    question: Which conversations have inbound messages across my organizations?
  - id: getConversation
    intent: Get a conversation
    question: Can I fetch one conversation by its ID?
  - id: listConversationMessages
    intent: List the messages in a conversation
    question: What is the full thread of a conversation?
  - id: replyToConversation
    intent: Reply to a conversation
    question: How do I answer a contact's message in an existing conversation?
  phrasing_ops: 4
  slug: politicalcomms-com-conversations-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Create, schedule, and report on email campaigns. Pause, resume, and test sends are deliverability decisions a human makes while watching a send, and live in the dashboard.
  name: politicalcomms-com Email Campaigns API
  phrasing_intents:
  - id: listEmailCampaigns
    intent: List email campaigns
    question: Which email campaigns have I sent?
  - id: createEmailCampaign
    intent: Create a draft email campaign
    question: How do I draft an email campaign to a list of contacts?
  - id: getEmailCampaign
    intent: Get an email campaign
    question: Why won't my campaign schedule?
  - id: scheduleEmailCampaign
    intent: Schedule or send an email campaign
    question: How do I send an email campaign right away?
  - id: unscheduleEmailCampaign
    intent: Unschedule an email campaign
    question: How do I take a scheduled campaign back to draft?
  - id: getEmailCampaignStats
    intent: Get email campaign stats
    question: How many people opened and clicked my campaign?
  phrasing_ops: 6
  slug: politicalcomms-com-email-campaigns-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Create email lists, read their contacts, and bulk-upsert or import addresses. To stop mailing someone use Email Suppressions, which survives a re-import.
  name: politicalcomms-com Email Lists API
  phrasing_intents:
  - id: listEmailLists
    intent: List email lists
    question: Which email lists does my organization have?
  - id: createEmailList
    intent: Create an email list
    question: How do I create a new email list?
  - id: getEmailList
    intent: Get an email list
    question: How many contacts are on a particular email list?
  - id: listEmailListContacts
    intent: List contacts on an email list
    question: Who is on a given email list?
  - id: addEmailListContacts
    intent: Add contacts to an email list
    question: How do I add a batch of contacts to an email list?
  - id: importEmailListContacts
    intent: Import contacts from a CSV URL
    question: How do I import a CSV of contacts into a new email list?
  phrasing_ops: 6
  slug: politicalcomms-com-email-lists-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Read the sender identities (From addresses) on your verified domains. Identities carry the physical mailing address and paid-for-by disclaimer, so they are created and edited in the dashboard.
  name: politicalcomms-com Email Senders API
  phrasing_intents:
  - id: listEmailSenders
    intent: List sender identities
    question: Which sender identities are set up in my organization?
  - id: getEmailSender
    intent: Get one sender identity
    question: What is configured on a specific sender identity?
  phrasing_ops: 2
  slug: politicalcomms-com-email-senders-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Read, add, and lift suppressions in bulk. This is the primitive for keeping your own opt-out record in sync with ours.
  name: politicalcomms-com Email Suppressions API
  phrasing_intents:
  - id: listEmailSuppressions
    intent: List suppressed email addresses
    question: Which email addresses are suppressed across my account?
  - id: addEmailSuppressions
    intent: Suppress email addresses
    question: How do I stop emails going to certain addresses?
  - id: removeEmailSuppressions
    intent: Unsuppress email addresses
    question: How do I lift email suppression on addresses?
  phrasing_ops: 3
  slug: politicalcomms-com-email-suppressions-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Create and read saved email templates.
  name: politicalcomms-com Email Templates API
  phrasing_intents:
  - id: listEmailTemplates
    intent: List email templates
    question: What email templates does my organization have?
  - id: createEmailTemplate
    intent: Create an email template
    question: How do I create a new email template from HTML?
  - id: getEmailTemplate
    intent: Get an email template
    question: Can I see the HTML of an email template?
  phrasing_ops: 3
  slug: politicalcomms-com-email-templates-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: List, import, and fetch media files.
  name: politicalcomms-com Media Files API
  phrasing_intents:
  - id: listMedia
    intent: List media files
    question: Which images and videos have I uploaded to Political Comms?
  - id: importMedia
    intent: Import a media file from a URL
    question: How do I upload a photo so it can be attached to a text message?
  - id: getMedia
    intent: Get a media file
    question: What is the status of a media file I imported?
  - id: deleteMedia
    intent: Delete a media file
    question: How do I permanently remove an image I no longer need?
  phrasing_ops: 4
  slug: politicalcomms-com-media-files-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: List descendant organizations and hierarchy.
  name: politicalcomms-com Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List organizations I can access
    question: Which organizations can my API key see?
  - id: getHierarchy
    intent: Get the organization hierarchy
    question: What brands and campaigns sit under each organization?
  phrasing_ops: 2
  slug: politicalcomms-com-organizations-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: List phone numbers across 10DLC campaigns and toll-free verifications.
  name: politicalcomms-com Phone Numbers API
  phrasing_intents:
  - id: listPhoneNumbers
    intent: List phone numbers across channels
    question: Which 10DLC and toll-free numbers does my political campaign have?
  phrasing_ops: 1
  slug: politicalcomms-com-phone-numbers-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: Create, edit, test, schedule, and inspect projects.
  name: politicalcomms-com Projects API
  phrasing_intents:
  - id: listProjects
    intent: List broadcast and survey projects
    question: Which text and survey projects exist in my organization?
  - id: createProject
    intent: Create a new broadcast or survey project
    question: What do I need to set up a brand-new broadcast project from scratch?
  - id: getAllProjectStats
    intent: Get aggregate project stats for a date range
    question: What are the total delivery and engagement numbers across all my projects?
  - id: getProject
    intent: Get a single project
    question: What are the details of one project?
  - id: updateProject
    intent: Edit an active project
    question: Can I change a project's sending numbers after it has been created?
  - id: getProjectStats
    intent: Get delivery and engagement stats for one project
    question: How many texts were delivered and opened for one project?
  - id: getProjectThroughput
    intent: Estimate send days and carrier limits for a project
    question: How many days will it take to send this project, and will it hit carrier caps?
  - id: getSurveyResults
    intent: Get topline survey results
    question: What are the top-line results of a survey project?
  phrasing_ops: 13
  slug: politicalcomms-com-projects-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: 'Read the sending domains in your organization and the DNS records to publish. Domains are added in the dashboard: DNS is published by hand, so creation is not part of the API.'
  name: politicalcomms-com Sending Domains API
  phrasing_intents:
  - id: listEmailDomains
    intent: List email sending domains
    question: Which email domains does my organization send mail from?
  - id: getEmailDomain
    intent: Get an email sending domain
    question: What DNS records do I need to publish for a sending domain?
  phrasing_ops: 2
  slug: politicalcomms-com-sending-domains-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: List toll-free verifications (carrier registrations) across your organization hierarchy.
  name: politicalcomms-com Toll-Free Verifications API
  phrasing_intents:
  - id: listTollFreeVerifications
    intent: List toll-free carrier registrations
    question: Which toll-free numbers have carrier registrations across my organization?
  - id: getTollFreeVerification
    intent: Get a toll-free verification
    question: What numbers does a particular toll-free verification cover?
  phrasing_ops: 2
  slug: politicalcomms-com-toll-free-verifications-api
- baseURL: https://api.politicalcomms.com/v1
  baseurl_source: declared
  description: List active link-tracking domains. Use the returned ids as `link_tracking_domain_id` on project create/update.
  name: politicalcomms-com Tracking Domains API
  phrasing_intents:
  - id: listTrackingDomains
    intent: List tracking domains
    question: Which tracking domains are available to my organization?
  phrasing_ops: 1
  slug: politicalcomms-com-tracking-domains-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/politicalcomms-com/capabilities/politicalcomms-com-capability-edges.yml
  title: politicalcomms-com Business Capability Map
  type: CapabilityMap
  url: capabilities/politicalcomms-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/politicalcomms-com/agentic-access/politicalcomms-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/politicalcomms-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/politicalcomms-com/rate-limits/politicalcomms-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/politicalcomms-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/politicalcomms-com/plans/politicalcomms-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/politicalcomms-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/politicalcomms-com/rules/politicalcomms-com-rules.yml
  title: ''
  type: Spectral
  url: rules/politicalcomms-com-rules.yml
- group: design
  href: https://artifacts.apis.io/politicalcomms-com/json-ld/politicalcomms-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/politicalcomms-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/politicalcomms-com/vocabulary/politicalcomms-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/politicalcomms-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/politicalcomms-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/politicalcomms-com/data-model/politicalcomms-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/politicalcomms-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/politicalcomms-com/cli/politicalcomms-com-cli.yml
  title: ''
  type: CLI
  url: cli/politicalcomms-com-cli.yml
- group: design
  href: https://artifacts.apis.io/politicalcomms-com/conventions/politicalcomms-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/politicalcomms-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/politicalcomms-com/conventions/politicalcomms-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/politicalcomms-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://politicalcomms.com/security
- group: auth
  href: https://artifacts.apis.io/politicalcomms-com/authentication/politicalcomms-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/politicalcomms-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/politicalcomms-com/errors/politicalcomms-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/politicalcomms-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/politicalcomms-com/conformance/politicalcomms-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/politicalcomms-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/politicalcomms-com/llms/politicalcomms-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/politicalcomms-com-llms.txt
- group: other
  href: https://artifacts.apis.io/politicalcomms-com/a2a/politicalcomms-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/politicalcomms-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/politicalcomms-com/mcp/politicalcomms-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/politicalcomms-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/politicalcomms-com/well-known/politicalcomms-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/politicalcomms-com-security.txt
- group: agent
  href: https://artifacts.apis.io/politicalcomms-com/well-known/politicalcomms-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/politicalcomms-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/politicalcomms-com/hosts/politicalcomms-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/politicalcomms-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/politicalcomms-com/vendors/politicalcomms-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/politicalcomms-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/politicalcomms-com/packages/politicalcomms-com-packages.yml
  title: ''
  type: SDKs
  url: packages/politicalcomms-com-packages.yml
- group: build
  href: https://artifacts.apis.io/politicalcomms-com/packages/politicalcomms-com-packages.yml
  title: ''
  type: Packages
  url: packages/politicalcomms-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.politicalcomms.com
- group: auth
  title: ''
  type: Security
  url: https://politicalcomms.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://politicalcomms.com/press/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://politicalcomms.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.politicalcomms.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.politicalcomms.com/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/politicalcomms-com/security/politicalcomms-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/politicalcomms-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/politicalcomms-com/security/politicalcomms-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/politicalcomms-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/politicalcomms-com/security/politicalcomms-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/politicalcomms-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://politicalcomms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.politicalcomms.com/
- group: company
  title: ''
  type: Blog
  url: https://politicalcomms.com/blog
- group: operate
  title: ''
  type: Support
  url: https://politicalcomms.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://politicalcomms.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://politicalcomms.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://politicalcomms.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.politicalcomms.com/introduction
- group: start
  title: ''
  type: SignUp
  url: https://app.politicalcomms.com/
- group: commercial
  href: https://artifacts.apis.io/politicalcomms-com/terms/politicalcomms-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/politicalcomms-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/politicalcomms-com/privacy/politicalcomms-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/politicalcomms-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/politicalcomms-com/compliance/politicalcomms-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/politicalcomms-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/politicalcomms-com/eligibility/politicalcomms-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/politicalcomms-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/politicalcomms-com/ai-preferences/politicalcomms-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/politicalcomms-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/politicalcomms-com/data-license/politicalcomms-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/politicalcomms-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://politicalcomms.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.politicalcomms.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.politicalcomms.com/.well-known/skills/index.json
created: '2026-10-30'
description: Political Comms provides a direct-to-carrier political texting platform that enables compliant, large‑scale SMS, MMS, and RCS messaging for campaigns, PACs, advocacy groups, fundraisers, and elected officials across the United States. Founded in 2019, the service offers fast delivery, high throughput, and tools for voter outreach, fundraising, and volunteer coordination.
finops:
- has_sources: true
  method: derived
  name: politicalcomms-com Finops
  primary_unit: ''
  service_category: ''
  slug: politicalcomms-com-finops
  template: true
image: https://politicalcomms.com/images/brand/pcomms-logo-left-of-text.png
json_schemas:
- name: ConversationMessage
  property_count: 10
  slug: politicalcomms-com-conversation-message
- name: Conversation
  property_count: 14
  slug: politicalcomms-com-conversation
- name: EmailCampaign
  property_count: 23
  slug: politicalcomms-com-email-campaign
- name: EmailDomain
  property_count: 9
  slug: politicalcomms-com-email-domain
- name: EmailListImport
  property_count: 13
  slug: politicalcomms-com-email-list-import
- name: EmailSenderIdentity
  property_count: 14
  slug: politicalcomms-com-email-sender-identity
- name: EmailSuppression
  property_count: 7
  slug: politicalcomms-com-email-suppression
- name: EmailTemplateLint
  property_count: 2
  slug: politicalcomms-com-email-template-lint
- name: EmailTemplate
  property_count: 7
  slug: politicalcomms-com-email-template
- name: HierarchyOrganization
  property_count: 11
  slug: politicalcomms-com-hierarchy-organization
jsonld:
- class_count: 23
  name: Politicalcomms Com Context
  property_count: 135
  slug: politicalcomms-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at politicalcomms.com requiring an API key.
  name: politicalcomms-com MCP Server
  slug: politicalcomms-com-mcp-yml
modified: '2026-10-30'
name: politicalcomms-com
nav: Providers
network: true
overview: 'politicalcomms-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including 10DLC Campaigns API, Analytics API, Billing API, and 15 more. Tagged areas include Company, Political, Messaging, SMS, and RCS.


  The politicalcomms-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  politicalcomms-com''s developer surface includes CLI, authentication, changelog, API reference, documentation, engineering blog, support, and 45 more developer resources.'
plans:
- name: politicalcomms-com Plans Pricing
  plan_count: 4
  slug: politicalcomms-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: politicalcomms-com Rate Limits
  slug: politicalcomms-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: politicalcomms-com API Rules
  rule_count: 75
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 8
  slug: politicalcomms-com-rules
score:
  band: exemplar
  composite: 72.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 20.4
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 70.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.69
  coverage:
    artifact_dirs: 49
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 78.4
    discoverability: 86.7
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 72.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/politicalcomms-com/politicalcomms-com-2026-11-03T141343.png
security:
- kind: authentication
  name: politicalcomms-com Authentication
  slug: politicalcomms-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: politicalcomms-com Domain Security
  slug: politicalcomms-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: politicalcomms-com Vulnerability Disclosure
  slug: politicalcomms-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: politicalcomms-com Trust Center
  slug: politicalcomms-com-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: create-email-campaign
  slug: politicalcomms-com-create-email-campaign
  url: https://artifacts.apis.io/politicalcomms-com/skills/politicalcomms-com-create-email-campaign.md
- name: create-project
  slug: politicalcomms-com-create-project
  url: https://artifacts.apis.io/politicalcomms-com/skills/politicalcomms-com-create-project.md
- name: list-organizations
  slug: politicalcomms-com-list-organizations
  url: https://artifacts.apis.io/politicalcomms-com/skills/politicalcomms-com-list-organizations.md
slug: politicalcomms-com
tags:
- Company
- Political
- Messaging
- SMS
- RCS
- Campaigns
website: https://politicalcomms.com/
---
