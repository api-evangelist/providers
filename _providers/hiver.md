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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api2.hiverhq.com/v1
  baseurl_source: declared
  description: The Conversations API from Hiver — 4 operation(s) for conversations.
  name: Hiver Conversations API
  phrasing_intents:
  - id: Conversations_conversations/get-conversations-in-the-inbox
    intent: List conversations in an inbox
    question: Which conversations are in a shared inbox?
  - id: Conversations_conversations/get-a-conversation-in-the-inbox
    intent: Get a conversation in an inbox
    question: How do I fetch one conversation in a shared inbox?
  - id: Conversations_conversations/update-conversation-in-the-inbox
    intent: Change a conversation's status, assignee or tags
    question: How do I change the status of a conversation in a shared inbox?
  - id: Conversations_conversations/update-conversation-in-the-inbox-copy
    intent: Create a shared draft reply to a conversation
    question: How do I create a shared draft reply to a conversation?
  - id: Conversations_conversations/create-note-on-conversation
    intent: Add a note to a conversation
    question: How do I add a note to a conversation in a shared inbox?
  phrasing_ops: 5
  slug: hiver-conversations-api
- baseURL: https://api2.hiverhq.com/v1
  baseurl_source: declared
  description: The Inbox API from Hiver — 6 operation(s) for inbox.
  name: Hiver Inbox API
  phrasing_intents:
  - id: Inbox_inbox/list-all-the-inboxes
    intent: List all inboxes
    question: Which inboxes do I have access to?
  - id: Inbox_inbox/get-an-inbox-by-id
    intent: Get an inbox
    question: What are the details of one inbox?
  - id: Inbox_inbox/get-all-users-in-the-inbox
    intent: List users in an inbox
    question: Who are the users on an inbox?
  - id: Inbox_inbox/search-users-in-the-inbox
    intent: Find a user in an inbox by email
    question: Can I find a user in an inbox by their email?
  - id: Inbox_inbox/get-tags-in-the-inbox
    intent: List tags in an inbox
    question: What tags exist in an inbox?
  - id: Inbox_inbox/create-tags-in-the-inbox
    intent: Create a tag in an inbox
    question: Can I add a new tag to an inbox?
  - id: Inbox_inbox/search-tags-in-the-inbox
    intent: Find a tag in an inbox by name
    question: Can I search an inbox's tags by name?
  phrasing_ops: 7
  slug: hiver-inbox-api
artifact_total: 15
asyncapis:
- description: ''
  name: Hiver Webhooks
  slug: hiver-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://hiverhq.com/feed
- group: other
  href: https://artifacts.apis.io/hiver/capabilities/hiver-capability-edges.yml
  title: Hiver Business Capability Map
  type: CapabilityMap
  url: capabilities/hiver-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hiver/overlays/hiver-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hiver-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://hiverhq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hiverhq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hiverhq.com/hiver-api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hiverhq.com/api-runner/hiverhq/hiver-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.hiverhq.com/hiver-api/hiver-api
- group: operate
  title: ''
  type: Support
  url: https://help.hiverhq.com/
- group: company
  title: ''
  type: Blog
  url: https://hiverhq.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GrexIt
- group: operate
  title: ''
  type: Roadmap
  url: https://updates.hiverhq.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.hiverhq.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hiverhq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hiverhq.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hiverhq.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hiverhq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hiverhq.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://hiverhq.com/disclosure
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.hiverhq.com/
- group: auth
  title: ''
  type: Compliance
  url: https://hiverhq.com/security-center
- group: build
  title: ''
  type: Integrations
  url: https://hiverhq.com/integrations
- group: design
  href: https://artifacts.apis.io/hiver/lifecycle/hiver-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hiver-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/hiver/changelog/hiver-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hiver-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/hiver/plans/hiver-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hiver-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hiver/rate-limits/hiver-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hiver-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hiver/conformance/hiver-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hiver-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hiver/security/hiver-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hiver-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hiver/security/hiver-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hiver-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hiver/security/hiver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiver-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hiver/well-known/hiver-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hiver-well-known.yml
- group: agent
  href: https://artifacts.apis.io/hiver/llms/hiver-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hiver-llms.txt
- group: build
  href: https://artifacts.apis.io/hiver/packages/hiver-packages.yml
  title: ''
  type: Packages
  url: packages/hiver-packages.yml
- group: agent
  href: https://artifacts.apis.io/hiver/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/hiver/terms/hiver-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hiver-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hiver/privacy/hiver-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hiver-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hiver/compliance/hiver-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hiver-compliance.yml
- group: other
  href: https://artifacts.apis.io/hiver/eligibility/hiver-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hiver-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hiver/ai-preferences/hiver-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hiver-ai-preferences.yml
created: '2026-08-22'
description: 'Hiver (Hiver Inc., originally GrexIt) builds an AI-powered customer service platform for teams that run support out of shared email addresses. It ships in two forms: Hiver in Gmail, a Chrome-extension helpdesk that turns shared inboxes like support@ and billing@ into assignable, SLA-tracked queues without leaving Gmail; and Hiver Omni, a standalone omnichannel platform covering email, live chat, Slack, voice, WhatsApp, a help center and a customer portal. Hiver publishes a public REST API for Shared Inboxes, conversations, users, tags and internal notes, documented on a Theneo developer portal with a downloadable OpenAPI 3.0.2 contract, and gates API access to its Pro plan and above.'
finops:
- has_sources: true
  method: derived
  name: Hiver Finops
  primary_unit: user/month
  service_category: ''
  slug: hiver-finops
  template: false
image: https://hiverhq.com/wp-content/uploads/2025/05/hiver-dark-logo@2x.png
layout: provider
modified: '2026-10-06'
name: Hiver
nav: Providers
network: true
overview: 'Hiver publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Conversations API and Inbox API. Tagged areas include Company, Customer Service, Help Desk, Shared Inbox, and Email.


  The Hiver catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hiver''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, pricing, and 32 more developer resources.'
plans:
- name: Hiver Plans Pricing
  plan_count: 4
  slug: hiver-plans-pricing
- name: Hiver Price Estimates
  plan_count: 0
  slug: hiver-price-estimates
random_paper: 22
rate_limits:
- limit_count: 2
  name: Hiver Rate Limits
  slug: hiver-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Hiver API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hiver-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.52
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 84.0
    contract_governance: 31.8
    contract_quality: 49.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 61.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hiver/hiver-2026-09-02T145747.png
security:
- kind: authentication
  name: Hiver Authentication
  slug: hiver-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hiver Domain Security
  slug: hiver-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hiver Vulnerability Disclosure
  slug: hiver-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Hiver Trust Center
  slug: hiver-trust-center
  summary_line: ISO/IEC 27001, SOC 2 Type II, HIPAA
skill_count: 3
skills:
- name: hiver-manage-inbox-tags
  slug: hiver-manage-inbox-tags
  url: https://artifacts.apis.io/hiver/skills/hiver-manage-inbox-tags.md
- name: hiver-post-internal-note
  slug: hiver-post-internal-note
  url: https://artifacts.apis.io/hiver/skills/hiver-post-internal-note.md
- name: hiver-triage-shared-inbox
  slug: hiver-triage-shared-inbox
  url: https://artifacts.apis.io/hiver/skills/hiver-triage-shared-inbox.md
slug: hiver
tags:
- Company
- Customer Service
- Help Desk
- Shared Inbox
- Email
- Ticketing
- Collaboration
- Gmail
- Google Workspace
- Omnichannel
- Live Chat
- Software-as-a-Service
- Artificial Intelligence
website: https://hiverhq.com/
---
