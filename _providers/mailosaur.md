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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Mailosaur Agentic Access
  operation_count: 28
  slug: mailosaur-agentic-access
  summary_line: 28 operations · 12 acting
api_count: 1
apis:
- baseURL: https://mailosaur.com/api
  baseurl_source: declared
  description: Operations for analyzing the content and deliverability of an email, including SpamAssassin scoring and per-provider deliverability reports.
  name: Mailosaur Analysis API
  phrasing_intents:
  - id: getSpamAnalysis
    intent: Check a test email for spam
    question: Will my email be flagged as spam by filters?
  - id: getDeliverabilityReport
    intent: Get a deliverability report for an email
    question: How can I tell if my email will actually reach recipients' inboxes?
  phrasing_ops: 2
  slug: mailosaur-analysis-api
- baseURL: https://mailosaur.com/api
  baseurl_source: declared
  description: Operations for managing virtual security devices and retrieving their current one-time passwords (OTPs), used to automate testing of app-based multi-factor authentication.
  name: Mailosaur Devices API
  phrasing_intents:
  - id: listDevices
    intent: List virtual security devices
    question: Which virtual MFA devices have I set up for testing?
  - id: createDevice
    intent: Create a virtual security device
    question: How do I save a virtual authenticator device to test two-factor logins?
  - id: deleteDevice
    intent: Delete a virtual security device
    question: How do I remove a virtual security device I no longer need?
  - id: getDeviceOtp
    intent: Get the current code from a saved device
    question: What is the current one-time password for my saved virtual device?
  - id: getOtpBySharedSecret
    intent: Get a one-time password from a shared secret
    question: Can I generate a TOTP code from a base32 secret without saving a device?
  phrasing_ops: 5
  slug: mailosaur-devices-api
- baseURL: https://mailosaur.com/api
  baseurl_source: declared
  description: Operations for downloading the raw content associated with a message — file attachments, the full EML source of an email, and rendered email previews.
  name: Mailosaur Files API
  phrasing_intents:
  - id: getAttachment
    intent: Download an email attachment
    question: How do I download a file attached to a test email?
  - id: getEmailFile
    intent: Download an email as an EML file
    question: Can I export a captured email as a raw .eml file?
  - id: getEmailPreview
    intent: Download an email client preview screenshot
    question: How do I download the screenshot of my email rendered in a real email client?
  phrasing_ops: 3
  slug: mailosaur-files-api
- baseURL: https://mailosaur.com/api
  baseurl_source: declared
  description: Operations for finding, retrieving, creating, forwarding, replying to, and deleting the email and SMS messages received by your Mailosaur inboxes.
  name: Mailosaur Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages in an inbox
    question: Which emails arrived in my test inbox in the last hour?
  - id: createMessage
    intent: Create and send a test email
    question: How do I send an email from my test inbox to trigger a workflow in my product?
  - id: deleteAllMessages
    intent: Delete every message in an inbox
    question: How do I clear out all emails from a test inbox before a test run?
  - id: searchMessages
    intent: Search for or wait on matching messages
    question: How do I find the email sent to a specific address in my test inbox?
  - id: getMessage
    intent: Get a message's full content
    question: How do I read the full body, links and attachments of one captured email?
  - id: deleteMessage
    intent: Delete a single message
    question: How do I delete just one email from my inbox?
  - id: forwardMessage
    intent: Forward a message to a verified address
    question: Can I simulate a user forwarding one of my emails to someone else?
  - id: replyToMessage
    intent: Reply to a message
    question: How do I simulate a user replying to an email or SMS my app sent?
  phrasing_ops: 9
  slug: mailosaur-messages-api
- baseURL: https://mailosaur.com/api
  baseurl_source: declared
  description: Operations for discovering the email clients available for generating email previews (screenshots of an email rendered in real clients).
  name: Mailosaur Previews API
  phrasing_intents:
  - id: listEmailClients
    intent: List email clients available for previews
    question: Which email clients can I render my email previews in?
  phrasing_ops: 1
  slug: mailosaur-previews-api
- baseURL: https://mailosaur.com/api
  baseurl_source: declared
  description: Operations for creating and managing your Mailosaur inboxes (servers). Inboxes group your tests together, each with its own domain and SMTP/POP3/IMAP credentials.
  name: Mailosaur Servers API
  phrasing_intents:
  - id: listServers
    intent: List inboxes
    question: Which test inboxes do I have on my account?
  - id: createServer
    intent: Create a new inbox
    question: How do I set up a new test inbox for my QA team?
  - id: getServer
    intent: Get an inbox's details
    question: What settings and user access does a specific inbox have?
  - id: updateServer
    intent: Rename an inbox or change its users
    question: How do I rename an existing inbox?
  - id: deleteServer
    intent: Delete an inbox and all its messages
    question: How do I permanently delete a test inbox I no longer use?
  - id: getServerPassword
    intent: Get an inbox's SMTP/POP3/IMAP password
    question: Where do I find the password to connect to my inbox over SMTP?
  phrasing_ops: 6
  slug: mailosaur-servers-api
- baseURL: https://mailosaur.com/api
  baseurl_source: declared
  description: Operations for inspecting your account's usage limits and recent transactional usage. These endpoints require authentication with an account-level API key.
  name: Mailosaur Usage API
  phrasing_intents:
  - id: getUsageLimits
    intent: Check account usage limits
    question: How close is my account to its email and SMS limits?
  - id: getUsageTransactions
    intent: Review recent usage transactions
    question: What usage did my account rack up over the past month?
  phrasing_ops: 2
  slug: mailosaur-usage-api
artifact_total: 35
collections:
- collection_type: open
  name: Mailosaur Analysis API
  slug: open-mailosaur-analysis-api
- collection_type: open
  name: Mailosaur Analysis Devices API
  slug: open-mailosaur-devices-api
- collection_type: open
  name: Mailosaur Analysis Files API
  slug: open-mailosaur-files-api
- collection_type: open
  name: Mailosaur Analysis Messages API
  slug: open-mailosaur-messages-api
- collection_type: open
  name: Mailosaur Analysis Servers API
  slug: open-mailosaur-servers-api
- collection_type: open
  name: Mailosaur Analysis Usage API
  slug: open-mailosaur-usage-api
common:
- group: other
  href: https://artifacts.apis.io/mailosaur/capabilities/mailosaur-capability-edges.yml
  title: Mailosaur Business Capability Map
  type: CapabilityMap
  url: capabilities/mailosaur-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailosaur/agentic-access/mailosaur-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailosaur-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mailosaur/security/mailosaur-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailosaur-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailosaur/security/mailosaur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailosaur-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mailosaur/authentication/mailosaur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailosaur-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mailosaur.com
- group: docs
  title: ''
  type: Documentation
  url: https://mailosaur.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/mailosaur
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mailosaur
- group: other
  title: ''
  type: X
  url: https://x.com/mailosaur
- group: company
  title: ''
  type: Blog
  url: https://mailosaur.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mailosaur.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailosaur.com
- group: commercial
  href: https://artifacts.apis.io/mailosaur/plans/mailosaur-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailosaur-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mailosaur/rate-limits/mailosaur-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailosaur-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailosaur/finops/mailosaur-finops.yml
  title: ''
  type: FinOps
  url: finops/mailosaur-finops.yml
- group: build
  href: https://artifacts.apis.io/mailosaur/packages/mailosaur-packages.yml
  title: ''
  type: Packages
  url: packages/mailosaur-packages.yml
- group: build
  href: https://artifacts.apis.io/mailosaur/packages/mailosaur-packages.yml
  title: ''
  type: SDKs
  url: packages/mailosaur-packages.yml
- group: build
  href: https://artifacts.apis.io/mailosaur/cli/mailosaur-cli.yml
  title: ''
  type: CLI
  url: cli/mailosaur-cli.yml
- group: agent
  href: https://artifacts.apis.io/mailosaur/mcp/mailosaur-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mailosaur-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mailosaur/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mailosaur/llms/mailosaur-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailosaur-llms.txt
- group: design
  href: https://artifacts.apis.io/mailosaur/conventions/mailosaur-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailosaur-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailosaur/errors/mailosaur-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailosaur-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailosaur/lifecycle/mailosaur-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailosaur-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailosaur/data-model/mailosaur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailosaur-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailosaur/conformance/mailosaur-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailosaur-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.mailosaur.com
- group: design
  href: https://artifacts.apis.io/mailosaur/vocabulary/mailosaur-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailosaur-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailosaur/rules/mailosaur-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mailosaur-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mailosaur/json-ld/mailosaur-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/mailosaur-context.jsonld
- group: docs
  href: https://artifacts.apis.io/mailosaur/json-schema/mailosaur-message.json
  title: ''
  type: JSONSchema
  url: json-schema/mailosaur-message.json
- group: docs
  href: https://artifacts.apis.io/mailosaur/json-schema/mailosaur-server.json
  title: ''
  type: JSONSchema
  url: json-schema/mailosaur-server.json
- group: docs
  href: https://artifacts.apis.io/mailosaur/json-schema/mailosaur-device.json
  title: ''
  type: JSONSchema
  url: json-schema/mailosaur-device.json
- group: build
  href: https://artifacts.apis.io/mailosaur/examples/mailosaur-search-messages-example.json
  title: ''
  type: Examples
  url: examples/mailosaur-search-messages-example.json
- group: build
  href: https://artifacts.apis.io/mailosaur/examples/mailosaur-create-server-example.json
  title: ''
  type: Examples
  url: examples/mailosaur-create-server-example.json
- group: build
  href: https://artifacts.apis.io/mailosaur/examples/mailosaur-get-otp-example.json
  title: ''
  type: Examples
  url: examples/mailosaur-get-otp-example.json
- group: build
  href: https://artifacts.apis.io/mailosaur/examples/mailosaur-deliverability-report-example.json
  title: ''
  type: Examples
  url: examples/mailosaur-deliverability-report-example.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mailosaur.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mailosaur.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mailosaur.com/docs/email-testing/sending-to-mailosaur
- group: operate
  title: ''
  type: Support
  url: https://mailosaur.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://mailosaur.com/app/signup
- group: start
  title: ''
  type: Login
  url: https://mailosaur.com/app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailosaur.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailosaur.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/mailosaur/mailosaur/documentation/6961255-6cc72dff-f576-451a-9023-b82dec84f95d
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://mailosaur.com/legal/enterprise-sla
- group: commercial
  href: https://artifacts.apis.io/mailosaur/terms/mailosaur-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailosaur-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailosaur/privacy/mailosaur-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailosaur-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailosaur/compliance/mailosaur-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mailosaur-compliance.yml
- group: other
  href: https://artifacts.apis.io/mailosaur/eligibility/mailosaur-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailosaur-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mailosaur/ai-preferences/mailosaur-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mailosaur-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mailosaur.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mailosaur.com/.well-known/skills/index.json
created: 2026-06-13
description: Mailosaur is an email and SMS testing platform for developers and QA teams. It provides a REST API for creating test inboxes, capturing and retrieving messages, running assertions, performing deliverability analysis, and integrating email and SMS testing into CI/CD pipelines. The platform supports authentication testing (TOTP/2FA), spam analysis, SPF/DKIM/DMARC validation, and connects via SMTP, POP3, and IMAP protocols.
examples:
- key_count: 3
  name: Mailosaur Create Server Example
  slug: mailosaur-create-server-example
- key_count: 3
  name: Mailosaur Deliverability Report Example
  slug: mailosaur-deliverability-report-example
- key_count: 3
  name: Mailosaur Get Otp Example
  slug: mailosaur-get-otp-example
- key_count: 3
  name: Mailosaur Search Messages Example
  slug: mailosaur-search-messages-example
finops:
- has_sources: true
  method: derived
  name: Mailosaur Finops
  primary_unit: subscription
  service_category: ''
  slug: mailosaur-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mailosaur.png
json_schemas:
- name: Device
  property_count: 2
  slug: mailosaur-device
- name: Message
  property_count: 13
  slug: mailosaur-message
- name: Server
  property_count: 4
  slug: mailosaur-server
jsonld:
- class_count: 38
  name: Mailosaur Context
  property_count: 7
  slug: mailosaur-context
layout: provider
modified: '2026-08-14'
name: Mailosaur
nav: Providers
network: true
overview: 'Mailosaur publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analysis API, Devices API, Files API, and 4 more. Tagged areas include Email Testing, SMS Testing, Developer Tools, QA Automation, and CI/CD.


  The Mailosaur catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mailosaur''s developer surface includes authentication, documentation, engineering blog, pricing, CLI, code examples, API reference, and 48 more developer resources.'
plans:
- name: Mailosaur Plans Pricing
  plan_count: 3
  slug: mailosaur-plans-pricing
- name: Mailosaur Price Estimates
  plan_count: 0
  slug: mailosaur-price-estimates
random_paper: 13
rate_limits:
- limit_count: 4
  name: Mailosaur Rate Limits
  slug: mailosaur-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Mailosaur — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: mailosaur-jsonschema-spectral-rules
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.9
  coverage:
    artifact_dirs: 42
    catalog_earned: 76.5
    catalog_earned_first_party: 24.0
    catalog_gap: 38.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 64.4
    developer_ergonomics: 76.2
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailosaur/mailosaur-2026-06-20T184900.png
security:
- kind: authentication
  name: Mailosaur Authentication
  slug: mailosaur-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mailosaur Domain Security
  slug: mailosaur-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mailosaur Trust Center
  slug: mailosaur-trust-center
  summary_line: ISO 27001:2022, PCI DSS, GDPR, UK Data Protection Act, CCPA
skill_count: 5
skills:
- name: Automate authenticator-app (TOTP) multi-factor login
  slug: mailosaur-automate-totp-mfa
  url: https://artifacts.apis.io/mailosaur/skills/mailosaur-automate-totp-mfa.md
- name: Check an email's deliverability and spam score before it ships
  slug: mailosaur-check-deliverability-and-spam
  url: https://artifacts.apis.io/mailosaur/skills/mailosaur-check-deliverability-and-spam.md
- name: Provision and tear down a disposable test inbox
  slug: mailosaur-provision-disposable-inbox
  url: https://artifacts.apis.io/mailosaur/skills/mailosaur-provision-disposable-inbox.md
- name: Test a password-reset or account-verification link end to end
  slug: mailosaur-test-password-reset-link
  url: https://artifacts.apis.io/mailosaur/skills/mailosaur-test-password-reset-link.md
- name: Verify a one-time passcode delivered by email or SMS
  slug: mailosaur-verify-otp-code
  url: https://artifacts.apis.io/mailosaur/skills/mailosaur-verify-otp-code.md
slug: mailosaur
tags:
- Email Testing
- SMS Testing
- Developer Tools
- QA Automation
- CI/CD
- SMTP
- TOTP
- Deliverability
website: https://mailosaur.com
---
