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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Zoho Mail Agentic Access
  operation_count: 23
  slug: zoho-mail-agentic-access
  summary_line: 23 operations · 10 acting
api_count: 1
apis:
- baseURL: https://mail.zoho.com/api
  baseurl_source: declared
  description: Manage email accounts, vacation replies, forwarding, and account settings
  name: Zoho Mail Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List my email accounts
    question: Which email accounts does my Zoho Mail user have access to?
  - id: getAccount
    intent: Get an email account's details
    question: What are the details of a specific email account?
  - id: updateAccount
    intent: Change a mailbox's settings
    question: Can I change a mailbox's display name after it is created?
  - id: adminUpdateAccount
    intent: Admin update a user's account settings
    question: Can an admin change a user's display name or email address?
  phrasing_ops: 4
  slug: zoho-mail-accounts-api
- baseURL: https://mail.zoho.com/api
  baseurl_source: declared
  description: Create and manage email folders
  name: Zoho Mail Folders API
  phrasing_intents:
  - id: listFolders
    intent: List folders in an account
    question: What folders exist in my Zoho Mail account?
  - id: createFolder
    intent: Create a folder
    question: How do I create a new folder in my mail account?
  - id: getFolder
    intent: Get a folder's details
    question: What are the details of a specific folder?
  - id: updateFolder
    intent: Rename, reposition or clear a folder
    question: How do I rename a folder or move it in the hierarchy?
  - id: deleteFolder
    intent: Delete a folder and its contents
    question: How do I delete a folder along with all the emails inside it?
  phrasing_ops: 5
  slug: zoho-mail-folders-api
- baseURL: https://mail.zoho.com/api
  baseurl_source: declared
  description: Send, receive, search, and manage email messages and attachments
  name: Zoho Mail Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages in a folder
    question: How do I list the emails in a folder on my Zoho Mail account?
  - id: sendMessage
    intent: Send an email
    question: How do I send an email from an account's inbox?
  - id: searchMessages
    intent: Search emails
    question: How do I find emails on my account that contain a keyword?
  - id: uploadAttachment
    intent: Upload an attachment
    question: How do I upload a file to attach to an email?
  - id: replyToMessage
    intent: Reply to an email
    question: How do I reply to an email I received?
  - id: viewMessages
    intent: View messages in a folder
    question: How do I view the details of emails in a folder?
  - id: updateMessage
    intent: Mark, move or label messages
    question: How do I mark several messages as read or unread at once?
  - id: deleteMessage
    intent: Permanently delete an email
    question: How do I permanently delete an email from a folder?
  phrasing_ops: 14
  slug: zoho-mail-messages-api
- baseURL: https://mail.zoho.com/api
  baseurl_source: declared
  description: Admin-level organization, domain, group, user, and policy management
  name: Zoho Mail Organization API
  phrasing_intents:
  - id: adminUpdateAccount
    intent: Admin update a user account
    question: How do I change a user's display name or email address in Zoho Mail?
  phrasing_ops: 1
  slug: zoho-mail-organization-api
artifact_total: 25
collections:
- collection_type: open
  name: Zoho Mail Accounts API
  slug: open-zoho-mail-accounts-api
- collection_type: open
  name: Zoho Mail Accounts Folders API
  slug: open-zoho-mail-folders-api
- collection_type: open
  name: Zoho Mail Accounts Messages API
  slug: open-zoho-mail-messages-api
- collection_type: open
  name: Zoho Mail Accounts Organization API
  slug: open-zoho-mail-organization-api
common:
- group: design
  href: https://artifacts.apis.io/zoho-mail/conventions/zoho-mail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-mail-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoho-mail/lifecycle/zoho-mail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-mail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-mail/rules/zoho-mail-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-mail-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-mail/json-ld/zoho-mail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-mail-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-mail/vocabulary/zoho-mail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-mail-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-mail/data-model/zoho-mail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-mail-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoho-mail/conformance/zoho-mail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-mail-conformance.yml
- group: other
  href: https://artifacts.apis.io/zoho-mail/overlays/zoho-mail-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zoho-mail-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zoho-mail/llms/zoho-mail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-mail-llms.txt
- group: build
  href: https://artifacts.apis.io/zoho-mail/mcp/zoho-mail-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zoho-mail-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zoho-mail/mcp/zoho-mail-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zoho-mail-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zoho-mail/well-known/zoho-mail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-mail-security.txt
- group: auth
  href: https://artifacts.apis.io/zoho-mail/well-known/zoho-mail-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-mail-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-mail/well-known/zoho-mail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-mail-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-mail/hosts/zoho-mail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-mail-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-mail/integrations/zoho-mail-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-mail-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-mail/vendors/zoho-mail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-mail-vendors.yml
- group: build
  href: https://artifacts.apis.io/zoho-mail/packages/zoho-mail-packages.yml
  title: ''
  type: SDKs
  url: packages/zoho-mail-packages.yml
- group: build
  href: https://artifacts.apis.io/zoho-mail/packages/zoho-mail-packages.yml
  title: ''
  type: Packages
  url: packages/zoho-mail-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: auth
  title: ''
  type: Security
  url: https://www.zoho.com/mail/security/email-encryption.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: other
  href: https://artifacts.apis.io/zoho-mail/capabilities/zoho-mail-capability-edges.yml
  title: Zoho Mail Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-mail-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zoho-mail/agentic-access/zoho-mail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-mail-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoho-mail/security/zoho-mail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-mail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-mail/security/zoho-mail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-mail-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoho-mail/authentication/zoho-mail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-mail-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-mail/scopes/zoho-mail-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-mail-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/mail/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/mail/help/api/overview.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/zoho-mail
- group: company
  title: ''
  type: Blog
  url: https://blog.zoho.com/mail
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/mail/zohomail-pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com
- group: other
  title: ''
  type: X
  url: https://x.com/zohomail
- group: commercial
  href: https://artifacts.apis.io/zoho-mail/plans/zoho-mail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-mail-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-mail/rate-limits/zoho-mail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-mail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-mail/finops/zoho-mail-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-mail-finops.yml
- group: company
  href: https://artifacts.apis.io/zoho-mail/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/zoho-mail/json-ld/zoho-mail.json
  title: ''
  type: JSONLD
  url: json-ld/zoho-mail.json
created: '2026-06-13'
description: Zoho Mail is an ad-free, privacy-first email and collaboration platform offering a comprehensive REST API for managing email accounts, folders, messages, contacts, calendars, and organizational email administration. The API supports 15 modules including Organization, Domains, Groups, Users, Mail Policy, Accounts, Folders, Labels, Email Messages, Signatures, Threads, Tasks, Bookmarks, Notes, and Logs. Authentication uses OAuth 2.0 and responses are returned in JSON format with region-specific base URLs for US, Europe, India, Australia, Japan, Canada, UAE, Saudi Arabia, and China deployments.
finops:
- has_sources: false
  method: generated
  name: Zoho Mail Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-mail-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-mail.png
json_schemas:
- name: Account
  property_count: 4
  slug: zoho-mail-account
- name: ApiResponse
  property_count: 2
  slug: zoho-mail-api-response
- name: Folder
  property_count: 5
  slug: zoho-mail-folder
- name: Message
  property_count: 9
  slug: zoho-mail-message
- name: SendMessageRequest
  property_count: 8
  slug: zoho-mail-send-message-request
- name: UpdateMessageRequest
  property_count: 4
  slug: zoho-mail-update-message-request
jsonld:
- class_count: 7
  name: Zoho Mail Context
  property_count: 27
  slug: zoho-mail-context
layout: provider
mcp_servers:
- description: 'Zoho Mail tools exposed through the Zoho MCP service: a user creates an MCP server in the Zoho MCP console, adds Zoho Mail tools, and the console generates a unique MCP URL for that server.'
  name: Zoho Mail MCP
  slug: zoho-mail-mcp
modified: '2026-06-13'
name: Zoho Mail
nav: Providers
network: true
overview: 'Zoho Mail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Folders API, Messages API, and 1 more. Tagged areas include Email, Mail, Collaboration, Messaging, and Calendar.


  The Zoho Mail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zoho Mail''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Zoho Mail Plans Pricing
  plan_count: 6
  slug: zoho-mail-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Zoho Mail Rate Limits
  slug: zoho-mail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Zoho Mail API Rules
  rule_count: 73
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 3
  slug: zoho-mail-rules
scopes:
- name: Zoho Mail Scopes
  scope_count: 11
  slug: zoho-mail-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: strong
  composite: 62.7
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
    base: 59.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.74
  coverage:
    artifact_dirs: 33
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 61.9
  previous_composite: 62.7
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
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zoho-mail/zoho-mail-2026-06-20T201942.png
security:
- kind: authentication
  name: Zoho Mail Authentication
  slug: zoho-mail-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zoho Mail Domain Security
  slug: zoho-mail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Mail Vulnerability Disclosure
  slug: zoho-mail-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoho-mail
tags:
- Email
- Mail
- Collaboration
- Messaging
- Calendar
- Contacts
- Organization Management
- Software-as-a-Service
website: https://www.zoho.com/mail/
---
