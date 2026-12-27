---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 2
  name: openmail-sh Agentic Access
  operation_count: 47
  slug: openmail-sh-agentic-access
  summary_line: 47 operations · 28 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: Downloading and extracting text from attachments
  name: openmail-sh Attachments API
  phrasing_intents:
  - id: getAttachment
    intent: Download an attachment
    question: How do I download the file attached to an email message?
  - id: getAttachmentText
    intent: Extract text from an attachment
    question: Can I read the text inside a PDF or DOCX attachment?
  phrasing_ops: 2
  slug: openmail-sh-attachments-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: 'Custom domains: add your own sending/receiving domain, publish DNS, and verify it'
  name: openmail-sh Domains API
  phrasing_intents:
  - id: createDomain
    intent: Add a custom domain
    question: How do I add a custom domain so I can create inboxes on it?
  - id: listDomains
    intent: List custom domains
    question: Which custom domains do I have on my account?
  - id: getDomain
    intent: Get a custom domain
    question: Has my new custom domain finished verifying yet?
  - id: updateDomain
    intent: Scope a custom domain to pods
    question: How do I restrict a custom domain so only certain pods can create inboxes on it?
  - id: deleteDomain
    intent: Delete a custom domain
    question: How do I remove a custom domain I no longer use?
  - id: verifyDomain
    intent: Re-check a custom domain's DNS
    question: My DNS records are published, but the domain still shows unverified — can I force a re-check?
  phrasing_ops: 6
  slug: openmail-sh-domains-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: Reporting bugs, friction, and feature requests to the OpenMail team
  name: openmail-sh Feedback API
  phrasing_intents:
  - id: createFeedback
    intent: Report a bug or feature request
    question: How do I report a bug or a confusing experience in OpenMail?
  phrasing_ops: 1
  slug: openmail-sh-feedback-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: Email inboxes and their webhook configuration
  name: openmail-sh Inboxes API
  phrasing_intents:
  - id: createInbox
    intent: Create an email inbox
    question: How do I create a new inbox for my agent to receive mail?
  - id: listInboxes
    intent: List inboxes
    question: Which email inboxes does my account have?
  - id: getInbox
    intent: Get an inbox's address and settings
    question: What address and display name does a particular inbox have?
  - id: updateInbox
    intent: Update an inbox's settings
    question: How do I change the sender display name on an existing inbox?
  - id: deleteInbox
    intent: Permanently delete an inbox
    question: How do I permanently delete an inbox and stop mail delivery to it?
  - id: rotateInboxWebhookSecret
    intent: Rotate an inbox's webhook signing secret
    question: How do I rotate the signing secret for an inbox's webhook?
  - id: testInboxWebhook
    intent: Send a test event to an inbox's webhook
    question: How do I test that my webhook URL is receiving events for an inbox?
  - id: createInboxApiKey
    intent: Create an API key scoped to one inbox
    question: How do I mint an API key that can only read and send from one inbox?
  phrasing_ops: 10
  slug: openmail-sh-inboxes-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: 'Sending limits: today''s cold outreach caps on new recipients, per account, inbox, and domain, and what raises them'
  name: openmail-sh Limits API
  phrasing_intents:
  - id: getColdCapLimits
    intent: Get today's new-recipient email caps
    question: How many new recipients can I email today before hitting the cold cap?
  phrasing_ops: 1
  slug: openmail-sh-limits-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: Sending and listing messages
  name: openmail-sh Messages API
  phrasing_intents:
  - id: sendEmail
    intent: Send an email from an inbox
    question: How do I send an email from one of my inboxes?
  - id: listMessages
    intent: List all messages in an inbox
    question: What emails have come into one of my inboxes?
  - id: getRawMessage
    intent: Download an inbound message as raw bytes
    question: Can I download the original raw bytes of an inbound email?
  - id: deleteMessage
    intent: Delete an email from an inbox
    question: How do I delete an email from an inbox?
  phrasing_ops: 4
  slug: openmail-sh-messages-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: Domains your organisation controls but does not send from. Prove ownership with one TXT record and mail to their addresses stops counting toward the cold outreach limits.
  name: openmail-sh Owned Domains API
  phrasing_intents:
  - id: listOwnedDomains
    intent: List domains I own
    question: Which domains does my organisation own for email?
  - id: createOwnedDomain
    intent: Register an owned domain
    question: How do I prove I control a domain so agents can email my staff?
  - id: getOwnedDomain
    intent: Get an owned domain's TXT record
    question: What TXT record do I need to publish for an owned domain?
  - id: deleteOwnedDomain
    intent: Remove an owned domain
    question: How do I stop agents from emailing my own staff?
  - id: verifyOwnedDomain
    intent: Verify an owned domain
    question: How do I confirm a domain is really mine?
  phrasing_ops: 5
  slug: openmail-sh-owned-domains-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: Isolated sub-accounts for your end users or tenants
  name: openmail-sh Pods API
  phrasing_intents:
  - id: createPod
    intent: Create a pod for a tenant
    question: How do I create an isolated sub-account for each of my end users?
  - id: listPods
    intent: List my account's pods
    question: Which isolated sub-accounts do I have for my end users?
  - id: getPod
    intent: Look up a pod by ID or client ID
    question: How do I find a pod's OpenMail ID when I only have my own client ID?
  - id: updatePod
    intent: Rename or re-map a pod's client ID
    question: Can I change the client ID I use to address a pod?
  - id: deletePod
    intent: Delete an empty pod
    question: How do I permanently delete a pod that is no longer used?
  - id: createPodApiKey
    intent: Mint an API key for a pod
    question: How do I mint an API key that can read and send from a pod's inboxes?
  - id: listPodApiKeys
    intent: List a pod's API keys
    question: Which API keys are scoped to a given pod?
  - id: deletePodApiKey
    intent: Revoke a pod API key
    question: How do I stop an integration from using a pod-scoped key?
  phrasing_ops: 8
  slug: openmail-sh-pods-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: Correspondent policy — provider-enforced allow/block rules and allowlist mode, scoped per account, pod, or inbox. Account-wide key only.
  name: openmail-sh Policy API
  phrasing_intents:
  - id: getPolicy
    intent: Read a scope's correspondent policy
    question: What inbound and outbound filtering modes does my inbox or pod use?
  - id: replacePolicy
    intent: Replace a scope's correspondent policy
    question: How do I set the inbound and outbound modes for an inbox in one call?
  - id: getPolicyAudit
    intent: List correspondent policy audit events
    question: Who changed the correspondent policy on my inbox recently?
  - id: setPolicyMode
    intent: Change a scope's correspondent policy mode
    question: How do I turn off filtering for inbound mail on an inbox?
  - id: addPolicyRule
    intent: Add an allow or block rule to a policy
    question: How do I allow emails from a specific domain to reach my inbox?
  - id: deletePolicyRule
    intent: Delete an email policy rule
    question: How do I remove a policy rule from an inbox?
  phrasing_ops: 6
  slug: openmail-sh-policy-api
- baseURL: https://api.openmail.sh
  baseurl_source: declared
  description: Conversation threads and read status
  name: openmail-sh Threads API
  phrasing_intents:
  - id: listThreads
    intent: List inbox threads
    question: How do I list only unread threads in an inbox?
  - id: getThreadMessages
    intent: Get a thread's messages
    question: How do I read every message in a thread?
  - id: deleteThread
    intent: Move a thread to Trash
    question: How do I move a thread to Trash?
  - id: updateThread
    intent: Mark a thread read or unread
    question: How do I mark a thread as read after processing?
  phrasing_ops: 4
  slug: openmail-sh-threads-api
artifact_total: 30
asyncapis:
- description: ''
  name: Openmail Sh Webhooks
  slug: openmail-sh-webhooks
common:
- group: other
  href: https://artifacts.apis.io/openmail-sh/capabilities/openmail-sh-capability-edges.yml
  title: openmail-sh Business Capability Map
  type: CapabilityMap
  url: capabilities/openmail-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openmail-sh/agentic-access/openmail-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openmail-sh-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/openmail-sh/rate-limits/openmail-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openmail-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openmail-sh/plans/openmail-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openmail-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openmail-sh/rules/openmail-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/openmail-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/openmail-sh/json-ld/openmail-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openmail-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/openmail-sh/vocabulary/openmail-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openmail-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openmail-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openmail-sh/asyncapi/openmail-sh-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openmail-sh-webhooks.yml
- group: design
  href: https://artifacts.apis.io/openmail-sh/data-model/openmail-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openmail-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/openmail-sh/cli/openmail-sh-cli.yml
  title: ''
  type: CLI
  url: cli/openmail-sh-cli.yml
- group: design
  href: https://artifacts.apis.io/openmail-sh/conventions/openmail-sh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/openmail-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/openmail-sh/conventions/openmail-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openmail-sh-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://openmail.sh/terms
- group: auth
  href: https://artifacts.apis.io/openmail-sh/authentication/openmail-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openmail-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/openmail-sh/errors/openmail-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openmail-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openmail-sh/conformance/openmail-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openmail-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openmail-sh/llms/openmail-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openmail-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/openmail-sh/a2a/openmail-sh-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openmail-sh-a2a.yml
- group: auth
  href: https://artifacts.apis.io/openmail-sh/well-known/openmail-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openmail-sh-security.txt
- group: agent
  href: https://artifacts.apis.io/openmail-sh/well-known/openmail-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openmail-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/openmail-sh/hosts/openmail-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openmail-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/openmail-sh/vendors/openmail-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openmail-sh-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://openmail.sh/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openmailsh
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openmail.sh/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.openmail.sh${path}`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openmail.sh/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/openmail-sh/security/openmail-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openmail-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openmail-sh/security/openmail-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmail-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openmail.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openmail.sh/
- group: company
  title: ''
  type: Blog
  url: https://openmail.sh/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://openmail.sh/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.openmail.sh/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openmail.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openmail.sh/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openmail.sh
- group: commercial
  href: https://artifacts.apis.io/openmail-sh/terms/openmail-sh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openmail-sh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openmail-sh/privacy/openmail-sh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openmail-sh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openmail-sh/eligibility/openmail-sh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openmail-sh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openmail-sh/ai-preferences/openmail-sh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openmail-sh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openmail-sh/data-license/openmail-sh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openmail-sh-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openmailsh/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openmailsh/hermes-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openmailsh/openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openmailsh/mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://openmail.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.openmail.sh/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.openmail.sh/.well-known/skills/index.json
created: '2026-10-30'
description: Openmail.sh is a developer-focused email service platform that provides programmable email sending, inbound routing, and webhook notifications. It enables applications to integrate email capabilities via simple RESTful APIs, offering features such as template management, analytics, and domain authentication. The service targets SaaS developers, marketers, and enterprises seeking to automate transactional and marketing communications while maintaining deliverability and compliance.
finops:
- has_sources: true
  method: derived
  name: openmail-sh Finops
  primary_unit: subscription
  service_category: ''
  slug: openmail-sh-finops
  template: false
image: https://openmail.sh/og-image.png
json_schemas:
- name: ApiKey
  property_count: 8
  slug: openmail-sh-api-key
- name: ColdCapLimits
  property_count: 9
  slug: openmail-sh-cold-cap-limits
- name: Domain
  property_count: 9
  slug: openmail-sh-domain
- name: Inbox
  property_count: 10
  slug: openmail-sh-inbox
- name: Message
  property_count: 17
  slug: openmail-sh-message
- name: OwnedDomain
  property_count: 7
  slug: openmail-sh-owned-domain
jsonld:
- class_count: 13
  name: Openmail Sh Context
  property_count: 60
  slug: openmail-sh-context
layout: provider
modified: '2026-10-30'
name: openmail-sh
nav: Providers
network: true
overview: 'openmail-sh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Attachments API, Domains API, Feedback API, and 7 more. Tagged areas include Company, Email, Artificial Intelligence, and Developers.


  The openmail-sh catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  openmail-sh''s developer surface includes CLI, authentication, getting-started guide, API reference, documentation, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: openmail-sh Plans Pricing
  plan_count: 3
  slug: openmail-sh-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 12
  name: openmail-sh Rate Limits
  slug: openmail-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: openmail-sh API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 8
  slug: openmail-sh-rules
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.15
  coverage:
    artifact_dirs: 41
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: openmail-sh Authentication
  slug: openmail-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: openmail-sh Domain Security
  slug: openmail-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: openmail-sh Vulnerability Disclosure
  slug: openmail-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: openmail-sh-add-and-verify-owned-domain
  slug: openmail-sh-add-and-verify-owned-domain
  url: https://artifacts.apis.io/openmail-sh/skills/openmail-sh-add-and-verify-owned-domain.md
- name: openmail-sh-create-and-retrieve-pod
  slug: openmail-sh-create-and-retrieve-pod
  url: https://artifacts.apis.io/openmail-sh/skills/openmail-sh-create-and-retrieve-pod.md
- name: openmail-sh-manage-inboxes
  slug: openmail-sh-manage-inboxes
  url: https://artifacts.apis.io/openmail-sh/skills/openmail-sh-manage-inboxes.md
- name: openmail-sh-send-email-and-list-messages
  slug: openmail-sh-send-email-and-list-messages
  url: https://artifacts.apis.io/openmail-sh/skills/openmail-sh-send-email-and-list-messages.md
slug: openmail-sh
tags:
- Company
- Email
- Artificial Intelligence
- Developers
website: https://openmail.sh/
---
