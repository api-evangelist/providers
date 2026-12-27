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
    agent_skills: documented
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 0
  name: JustEmails Agentic Access
  operation_count: 217
  slug: justemails-app-agentic-access
  summary_line: 217 operations · 118 acting
api_count: 1
apis:
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The account API from JustEmails — 7 operation(s) for account.
  name: JustEmails Account API
  slug: justemails-app-account-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The Analytics API from JustEmails — 3 operation(s) for analytics.
  name: JustEmails Analytics API
  slug: justemails-app-analytics-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The api-keys API from JustEmails — 3 operation(s) for api-keys.
  name: JustEmails API Keys API
  slug: justemails-app-api-keys-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The Billing API from JustEmails — 9 operation(s) for billing.
  name: JustEmails Billing API
  slug: justemails-app-billing-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The compliance API from JustEmails — 2 operation(s) for compliance.
  name: JustEmails Compliance API
  slug: justemails-app-compliance-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The compose API from JustEmails — 1 operation(s) for compose.
  name: JustEmails Compose API
  slug: justemails-app-compose-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The contacts API from JustEmails — 1 operation(s) for contacts.
  name: JustEmails Contacts API
  slug: justemails-app-contacts-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The Domains API from JustEmails — 26 operation(s) for domains.
  name: JustEmails Domains API
  slug: justemails-app-domains-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The Emails API from JustEmails — 17 operation(s) for emails.
  name: JustEmails Emails API
  slug: justemails-app-emails-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The external-accounts API from JustEmails — 11 operation(s) for external-accounts.
  name: JustEmails External Accounts API
  slug: justemails-app-external-accounts-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The external API from JustEmails — 1 operation(s) for external.
  name: JustEmails External API
  slug: justemails-app-external-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The identities API from JustEmails — 1 operation(s) for identities.
  name: JustEmails Identities API
  slug: justemails-app-identities-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The inbox API from JustEmails — 1 operation(s) for inbox.
  name: JustEmails Inbox API
  slug: justemails-app-inbox-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The Mailboxes API from JustEmails — 4 operation(s) for mailboxes.
  name: JustEmails Mailboxes API
  slug: justemails-app-mailboxes-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The me API from JustEmails — 10 operation(s) for me.
  name: JustEmails Me API
  slug: justemails-app-me-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The messages API from JustEmails — 2 operation(s) for messages.
  name: JustEmails Messages API
  slug: justemails-app-messages-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The migration API from JustEmails — 32 operation(s) for migration.
  name: JustEmails Migration API
  slug: justemails-app-migration-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The oauth API from JustEmails — 2 operation(s) for oauth.
  name: JustEmails OAuth API
  slug: justemails-app-oauth-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The org API from JustEmails — 13 operation(s) for org.
  name: JustEmails Org API
  slug: justemails-app-org-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The saved-replies API from JustEmails — 2 operation(s) for saved-replies.
  name: JustEmails Saved Replies API
  slug: justemails-app-saved-replies-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The Send API from JustEmails — 3 operation(s) for send.
  name: JustEmails Send API
  slug: justemails-app-send-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The spam API from JustEmails — 2 operation(s) for spam.
  name: JustEmails Spam API
  slug: justemails-app-spam-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The status API from JustEmails — 1 operation(s) for status.
  name: JustEmails Status API
  slug: justemails-app-status-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The suppressions API from JustEmails — 2 operation(s) for suppressions.
  name: JustEmails Suppressions API
  slug: justemails-app-suppressions-api
- baseURL: https://justemails.app
  baseurl_source: declared
  description: The Webhooks API from JustEmails — 5 operation(s) for webhooks.
  name: JustEmails Webhooks API
  slug: justemails-app-webhooks-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/justemails-app/capabilities/justemails-app-capability-edges.yml
  title: JustEmails Business Capability Map
  type: CapabilityMap
  url: capabilities/justemails-app-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://justemails.app/blog/email-for-your-own-domain-the-complete-setup
- group: agent
  href: https://artifacts.apis.io/justemails-app/agentic-access/justemails-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/justemails-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/justemails-app/plans/justemails-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justemails-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/justemails-app/rules/justemails-app-rules.yml
  title: ''
  type: Spectral
  url: rules/justemails-app-rules.yml
- group: design
  href: https://artifacts.apis.io/justemails-app/json-ld/justemails-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/justemails-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/justemails-app/vocabulary/justemails-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/justemails-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/justemails-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/justemails-app/data-model/justemails-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/justemails-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/justemails-app/conventions/justemails-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/justemails-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/justemails-app/conventions/justemails-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/justemails-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/justemails-app/errors/justemails-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/justemails-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/justemails-app/conformance/justemails-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justemails-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justemails-app/llms/justemails-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justemails-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/justemails-app/well-known/justemails-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/justemails-app-security.txt
- group: agent
  href: https://artifacts.apis.io/justemails-app/well-known/justemails-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justemails-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/justemails-app/hosts/justemails-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justemails-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justemails.app/terms
- group: auth
  title: ''
  type: Security
  url: https://justemails.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justemails.app/privacy
- group: start
  title: ''
  type: Login
  url: https://justemails.app/login
- group: company
  title: ''
  type: Blog
  url: https://justemails.app/blog
- group: auth
  href: https://artifacts.apis.io/justemails-app/authentication/justemails-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justemails-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/justemails-app/security/justemails-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/justemails-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/justemails-app/security/justemails-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justemails-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justemails.app/
- group: docs
  title: ''
  type: Documentation
  url: https://justemails.app/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://justemails.app/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://justemails.app/pricing
- group: operate
  title: ''
  type: Status
  url: https://justemails.app/status
- group: company
  title: ''
  type: About
  url: https://justemails.app/about
created: '2026-11-13'
description: JustEmails provides unlimited custom‑domain email hosting with a single inbox per user. It offers auto‑DNS configuration, full IMAP/SMTP access, and a flat $49 per year pricing model without seat‑based fees. Built by Velocity Digital Labs LLC, the service targets individuals and agencies managing multiple domains, delivering a unified dashboard, 10 GB storage per mailbox, and a modern MCP + REST API for integration.
image: https://justemails.app/og-image.png
json_schemas:
- name: Domain
  property_count: 4
  slug: justemails-app-domain
- name: Email
  property_count: 14
  slug: justemails-app-email
- name: Mailbox
  property_count: 6
  slug: justemails-app-mailbox
- name: Message
  property_count: 4
  slug: justemails-app-message
- name: SendTransactionalRequest
  property_count: 13
  slug: justemails-app-send-transactional-request
jsonld:
- class_count: 6
  name: Justemails App Context
  property_count: 34
  slug: justemails-app-context
layout: provider
modified: '2026-11-13'
name: JustEmails
nav: Providers
network: true
overview: 'JustEmails publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Analytics API, API Keys API, and 22 more. Tagged areas include Email, Hosting, Custom-Domain, and MCP.


  The JustEmails catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JustEmails'' developer surface includes getting-started guide, engineering blog, authentication, documentation, API reference, pricing, status page, and 24 more developer resources.'
plans:
- name: JustEmails Plans Pricing
  plan_count: 4
  slug: justemails-app-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: JustEmails API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 4
  slug: justemails-app-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.35
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 69.8
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/justemails-app/justemails-app-2026-12-08T222222.png
security:
- kind: authentication
  name: JustEmails Authentication
  slug: justemails-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: JustEmails Domain Security
  slug: justemails-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JustEmails Vulnerability Disclosure
  slug: justemails-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: transactional-email
  slug: justemails-app-transactional-email
  url: https://artifacts.apis.io/justemails-app/skills/justemails-app-transactional-email.md
slug: justemails-app
tags:
- Email
- Hosting
- Custom-Domain
- MCP
website: https://justemails.app/
---
