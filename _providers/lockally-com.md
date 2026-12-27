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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 3
  name: Lockally Agentic Access
  operation_count: 190
  slug: lockally-com-agentic-access
  summary_line: 190 operations · 109 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Paid add-on features (activation, cancellation)
  name: Lockally Add Ons API
  slug: lockally-com-add-ons-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Tenant-admin login (email+password → session token for app.lockally.com)
  name: Lockally Admin API
  slug: lockally-com-admin-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Tenant-admin team management (invite, list, disable, delete)
  name: Lockally Admins API
  slug: lockally-com-admins-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: 'AI-native agent surface: inboxes, threads, drafts, grants (per-mailbox authorization)'
  name: Lockally Agents API
  slug: lockally-com-agents-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Metered LLM features (thread classification; BYOK or prepaid AI units)
  name: Lockally AI API
  slug: lockally-com-ai-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Email aliases (forwarders) on verified tenant domains
  name: Lockally Aliases API
  slug: lockally-com-aliases-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: API key lifecycle
  name: Lockally API Keys API
  slug: lockally-com-api-keys-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Plan, subscription checkout, and send-unit purchases
  name: Lockally Billing API
  slug: lockally-com-billing-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Calendars, events, members, policies, security, and integrations
  name: Lockally Calendars API
  slug: lockally-com-calendars-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Contact list management and membership
  name: Lockally Contact Lists API
  slug: lockally-com-contact-lists-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Contact records (internal and external)
  name: Lockally Contacts API
  slug: lockally-com-contacts-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: 'Tenant dashboard: user insights, audit, integrations, health, security, storage'
  name: Lockally Dashboard API
  slug: lockally-com-dashboard-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Global address list (GAL), directory permissions, stats
  name: Lockally Directory API
  slug: lockally-com-directory-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Internal distribution / mailing lists
  name: Lockally Distribution Lists API
  slug: lockally-com-distribution-lists-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Tenant-owned mail domains and DNS verification
  name: Lockally Domains API
  slug: lockally-com-domains-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Agent draft review and approval (HITL)
  name: Lockally Drafts API
  slug: lockally-com-drafts-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: End-to-end encryption key management
  name: Lockally Encryption API
  slug: lockally-com-encryption-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Liveness checks
  name: Lockally Health API
  slug: lockally-com-health-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: IP pool assignment and dedicated IP requests
  name: Lockally Ip Pools API
  slug: lockally-com-ip-pools-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Mailboxes on verified tenant domains
  name: Lockally Mailboxes API
  slug: lockally-com-mailboxes-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Email migration from external providers (IMAP, Google, Microsoft)
  name: Lockally Migrations API
  slug: lockally-com-migrations-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Bookable resources (meeting rooms, equipment)
  name: Lockally Resources API
  slug: lockally-com-resources-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Programmatic outbound mail (single, batch, scheduled, templated) + delivery stats
  name: Lockally Send API
  slug: lockally-com-send-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Self-serve tenant registration (public, no auth)
  name: Lockally Signup API
  slug: lockally-com-signup-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Suppression list, recipients Lockally won't mail (unsubscribes, complaints, hard bounces)
  name: Lockally Suppressions API
  slug: lockally-com-suppressions-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Reusable email templates with {{variable}} substitution
  name: Lockally Templates API
  slug: lockally-com-templates-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Operations on the calling tenant
  name: Lockally Tenant API
  slug: lockally-com-tenant-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: Test mode (lk_test_* keys)
  name: Lockally Test API
  slug: lockally-com-test-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: End-user (mailbox user) lifecycle
  name: Lockally Users API
  slug: lockally-com-users-api
- baseURL: https://api.lockally.com
  baseurl_source: declared
  description: HMAC-signed event subscriptions
  name: Lockally Webhooks API
  slug: lockally-com-webhooks-api
artifact_total: 51
asyncapis:
- description: ''
  name: Lockally Com Webhooks
  slug: lockally-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/lockally-com/capabilities/lockally-com-capability-edges.yml
  title: Lockally Business Capability Map
  type: CapabilityMap
  url: capabilities/lockally-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lockally-com/agentic-access/lockally-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lockally-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lockally-com/rate-limits/lockally-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lockally-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lockally-com/plans/lockally-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lockally-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lockally-com/rules/lockally-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lockally-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lockally-com/json-ld/lockally-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lockally-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lockally-com/vocabulary/lockally-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lockally-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lockally-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lockally-com/asyncapi/lockally-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lockally-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lockally-com/data-model/lockally-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lockally-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lockally-com/changelog/lockally-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lockally-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/lockally-com/conventions/lockally-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lockally-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lockally-com/conventions/lockally-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lockally-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lockally-com/authentication/lockally-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lockally-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lockally-com/errors/lockally-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lockally-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lockally-com/conformance/lockally-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lockally-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lockally-com/llms/lockally-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lockally-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lockally-com/well-known/lockally-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lockally-com-security.txt
- group: auth
  href: https://artifacts.apis.io/lockally-com/well-known/lockally-com-mail-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lockally-com-mail-security.txt
- group: auth
  href: https://artifacts.apis.io/lockally-com/well-known/lockally-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lockally-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/lockally-com/well-known/lockally-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lockally-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/lockally-com/well-known/lockally-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lockally-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lockally-com/hosts/lockally-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lockally-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lockally-com/vendors/lockally-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lockally-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/lockally-com/packages/lockally-com-packages.yml
  title: ''
  type: SDKs
  url: packages/lockally-com-packages.yml
- group: build
  href: https://artifacts.apis.io/lockally-com/packages/lockally-com-packages.yml
  title: ''
  type: Packages
  url: packages/lockally-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://lockally.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lockally.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lockally.com
- group: auth
  title: ''
  type: Security
  url: https://lockally.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://lockally.com/roadmap/
- group: company
  title: ''
  type: Newsroom
  url: https://lockally.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.lockally.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LockallyInc
- group: operate
  title: ''
  type: ChangeLog
  url: https://lockally.com/changelog
- group: auth
  href: https://artifacts.apis.io/lockally-com/scopes/lockally-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lockally-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lockally-com/security/lockally-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lockally-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lockally-com/security/lockally-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lockally-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lockally.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.lockally.com
- group: docs
  title: ''
  type: Documentation
  url: https://lockally.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://lockally.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lockally.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://lockally.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://lockally.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://lockally.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lockally.com/legal/privacy/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lockallyinc/lockally-mcp
created: '2026-11-17'
description: Lockally is a business email and email API company based in Nigeria. It offers managed custom‑domain mailboxes, a transactional email API, AI‑agent inboxes, and a developer platform with SDKs and sandbox. Founded August 2026, Lockally Tech Ltd aims to give African businesses control over their email data and easy migration.
image: https://lockally.com/og/home.png
json_schemas:
- name: APIKey
  property_count: 11
  slug: lockally-com-apikey
- name: BillingStatus
  property_count: 15
  slug: lockally-com-billing-status
- name: Calendar
  property_count: 15
  slug: lockally-com-calendar
- name: Message
  property_count: 13
  slug: lockally-com-message
- name: MigrationMailbox
  property_count: 19
  slug: lockally-com-migration-mailbox
- name: SendMessage
  property_count: 15
  slug: lockally-com-send-message
jsonld:
- class_count: 75
  name: Lockally Com Context
  property_count: 282
  slug: lockally-com-context
layout: provider
modified: '2026-11-17'
name: Lockally
nav: Providers
network: true
overview: 'Lockally publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Add Ons API, Admin API, Admins API, and 27 more. Tagged areas include Email, Software-as-a-Service, Nigeria, and Business.


  The Lockally catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Lockally''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 41 more developer resources.'
plans:
- name: Lockally Plans Pricing
  plan_count: 4
  slug: lockally-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 9
  name: Lockally Rate Limits
  slug: lockally-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Lockally API Rules
  rule_count: 67
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 8
  slug: lockally-com-rules
scopes:
- name: Lockally Scopes
  scope_count: 2
  slug: lockally-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 75.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 66.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.29
  coverage:
    artifact_dirs: 31
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 64.5
    discoverability: 76.8
    operational_transparency: 83.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 75.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/lockally-com/lockally-com-2026-12-08T225134.png
security:
- kind: authentication
  name: Lockally Authentication
  slug: lockally-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lockally Domain Security
  slug: lockally-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lockally Vulnerability Disclosure
  slug: lockally-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: lockally-com-billing-checkout
  slug: lockally-com-billing-checkout
  url: https://artifacts.apis.io/lockally-com/skills/lockally-com-billing-checkout.md
- name: lockally-com-create-and-retrieve-user
  slug: lockally-com-create-and-retrieve-user
  url: https://artifacts.apis.io/lockally-com/skills/lockally-com-create-and-retrieve-user.md
- name: lockally-com-manage-webhooks
  slug: lockally-com-manage-webhooks
  url: https://artifacts.apis.io/lockally-com/skills/lockally-com-manage-webhooks.md
- name: lockally-com-start-reply-conversation
  slug: lockally-com-start-reply-conversation
  url: https://artifacts.apis.io/lockally-com/skills/lockally-com-start-reply-conversation.md
- name: lockally-com-update-gal-and-rebuild-index
  slug: lockally-com-update-gal-and-rebuild-index
  url: https://artifacts.apis.io/lockally-com/skills/lockally-com-update-gal-and-rebuild-index.md
slug: lockally-com
tags:
- Email
- Software-as-a-Service
- Nigeria
- Business
website: https://lockally.com/
---
