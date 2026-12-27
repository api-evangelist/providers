---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Mailbuttons Agentic Access
  operation_count: 29
  slug: mailbuttons-com-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 1
apis:
- baseURL: https://mbag.ai/api
  baseurl_source: declared
  description: OTP signup/sign-in (sign-in is sign-up)
  name: Mailbuttons Auth API
  slug: mailbuttons-com-auth-api
- baseURL: https://mbag.ai/api
  baseurl_source: declared
  description: The jmap API from Mailbuttons — 2 operation(s) for jmap.
  name: Mailbuttons Jmap API
  slug: mailbuttons-com-jmap-api
- baseURL: https://mbag.ai/api
  baseurl_source: declared
  description: The mailboxes API from Mailbuttons — 2 operation(s) for mailboxes.
  name: Mailbuttons Mailboxes API
  slug: mailbuttons-com-mailboxes-api
- baseURL: https://mbag.ai/api
  baseurl_source: declared
  description: The memory API from Mailbuttons — 5 operation(s) for memory.
  name: Mailbuttons Memory API
  slug: mailbuttons-com-memory-api
- baseURL: https://mbag.ai/api
  baseurl_source: declared
  description: The policy API from Mailbuttons — 1 operation(s) for policy.
  name: Mailbuttons Policy API
  slug: mailbuttons-com-policy-api
- baseURL: https://mbag.ai/api
  baseurl_source: declared
  description: The send API from Mailbuttons — 1 operation(s) for send.
  name: Mailbuttons Send API
  slug: mailbuttons-com-send-api
- baseURL: https://mbag.ai/api
  baseurl_source: declared
  description: The threads API from Mailbuttons — 8 operation(s) for threads.
  name: Mailbuttons Threads API
  slug: mailbuttons-com-threads-api
- baseURL: https://mbag.ai/api
  baseurl_source: declared
  description: The webhooks API from Mailbuttons — 2 operation(s) for webhooks.
  name: Mailbuttons Webhooks API
  slug: mailbuttons-com-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Mailbuttons Com Webhooks
  slug: mailbuttons-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mailbuttons-com/capabilities/mailbuttons-com-capability-edges.yml
  title: Mailbuttons Business Capability Map
  type: CapabilityMap
  url: capabilities/mailbuttons-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailbuttons-com/agentic-access/mailbuttons-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailbuttons-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailbuttons-com/plans/mailbuttons-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailbuttons-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailbuttons-com/rules/mailbuttons-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailbuttons-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailbuttons-com/json-ld/mailbuttons-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailbuttons-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailbuttons-com/vocabulary/mailbuttons-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailbuttons-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailbuttons-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailbuttons-com/asyncapi/mailbuttons-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailbuttons-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailbuttons-com/data-model/mailbuttons-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailbuttons-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mailbuttons.com/trust/
- group: design
  href: https://artifacts.apis.io/mailbuttons-com/errors/mailbuttons-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailbuttons-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailbuttons-com/conformance/mailbuttons-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailbuttons-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailbuttons-com/llms/mailbuttons-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailbuttons-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailbuttons-com/well-known/mailbuttons-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailbuttons-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailbuttons-com/hosts/mailbuttons-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailbuttons-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailbuttons-com/vendors/mailbuttons-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailbuttons-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://mailbuttons.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailbuttons
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mailbuttons.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://mailbuttons.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/mailbuttons-com/authentication/mailbuttons-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailbuttons-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailbuttons-com/security/mailbuttons-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailbuttons-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mailbuttons-com/security/mailbuttons-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailbuttons-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailbuttons.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mailbuttons.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://mailbuttons.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://mailbuttons.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailbuttons.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailbuttons.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://mailbuttons.com/contact/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailbuttons/mcp-server
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mailbuttons.com/.well-known/skills/index.json
created: '2026-11-17'
description: Mailbuttons provides AI-powered email agents that automate business communications. Each agent has its own email address and a single job, such as quoting, sales outreach, or newsletter drafting. Users sign in with an email code, select an agent, and the AI handles the email workflow, requiring human approval before sending. The platform integrates with existing rate cards and supports WhatsApp and voice extensions in the roadmap.
image: https://mailbuttons.com/og-image.png
json_schemas:
- name: FullEmailMessage
  property_count: 11
  slug: mailbuttons-com-full-email-message
- name: MailPolicy
  property_count: 6
  slug: mailbuttons-com-mail-policy
- name: MailboxWithDomain
  property_count: 10
  slug: mailbuttons-com-mailbox-with-domain
- name: PolicyResponse
  property_count: 4
  slug: mailbuttons-com-policy-response
- name: ReplyResponse
  property_count: 4
  slug: mailbuttons-com-reply-response
- name: WebhookRecord
  property_count: 8
  slug: mailbuttons-com-webhook-record
jsonld:
- class_count: 25
  name: Mailbuttons Com Context
  property_count: 68
  slug: mailbuttons-com-context
layout: provider
modified: '2026-11-17'
name: Mailbuttons
nav: Providers
network: true
overview: 'Mailbuttons publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Jmap API, Mailboxes API, and 5 more. Tagged areas include AI Agents and Quoting.


  The Mailbuttons catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mailbuttons'' developer surface includes API reference, authentication, documentation, pricing, engineering blog, support, and 26 more developer resources.'
plans:
- name: Mailbuttons Plans Pricing
  plan_count: 2
  slug: mailbuttons-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Mailbuttons API Rules
  rule_count: 56
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 6
  slug: mailbuttons-com-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.87
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 45.9
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mailbuttons-com/mailbuttons-com-2026-12-08T225754.png
security:
- kind: authentication
  name: Mailbuttons Authentication
  slug: mailbuttons-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mailbuttons Domain Security
  slug: mailbuttons-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mailbuttons Trust Center
  slug: mailbuttons-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: mailbuttons-com-jmap-session-request
  slug: mailbuttons-com-jmap-session-request
  url: https://artifacts.apis.io/mailbuttons-com/skills/mailbuttons-com-jmap-session-request.md
- name: mailbuttons-com-list-threads-and-messages
  slug: mailbuttons-com-list-threads-and-messages
  url: https://artifacts.apis.io/mailbuttons-com/skills/mailbuttons-com-list-threads-and-messages.md
- name: mailbuttons-com-manage-webhooks
  slug: mailbuttons-com-manage-webhooks
  url: https://artifacts.apis.io/mailbuttons-com/skills/mailbuttons-com-manage-webhooks.md
- name: mailbuttons-com-otp-login
  slug: mailbuttons-com-otp-login
  url: https://artifacts.apis.io/mailbuttons-com/skills/mailbuttons-com-otp-login.md
slug: mailbuttons-com
tags:
- AI Agents
- Quoting
website: https://mailbuttons.com/
---
