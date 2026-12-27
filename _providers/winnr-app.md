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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 4
  name: Winnr Agentic Access
  operation_count: 131
  slug: winnr-app-agentic-access
  summary_line: 131 operations · 79 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Account management operations
  name: Winnr Account API
  slug: winnr-app-account-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: The Brand API from Winnr, for brand.
  name: Winnr Brand API
  slug: winnr-app-brand-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Email domain operations
  name: Winnr Domains API
  slug: winnr-app-domains-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Reusable email user persona templates (name + username combos)
  name: Winnr Email User Templates API
  slug: winnr-app-email-user-templates-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Email user (mailbox) operations
  name: Winnr Email Users API
  slug: winnr-app-email-users-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Data export operations (rate limited to 1 per 5 seconds)
  name: Winnr Export API
  slug: winnr-app-export-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Email inbox operations
  name: Winnr Inbox API
  slug: winnr-app-inbox-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Async job status
  name: Winnr Jobs API
  slug: winnr-app-jobs-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Message-ID mapping lookups. When mail egresses through an upstream email provider, the provider assigns its own `Message-ID` at delivery time — these endpoints map between the id you submitted and the
  name: Winnr Messages API
  slug: winnr-app-messages-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: The Onboarding API from Winnr, for onboarding.
  name: Winnr Onboarding API
  slug: winnr-app-onboarding-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Browse and purchase pre-warmed domains and mailboxes. Gated per account — contact support if you receive a 403.
  name: Winnr Pre-warmed Marketplace API
  slug: winnr-app-pre-warmed-marketplace-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: The Reseller API from Winnr, for reseller.
  name: Winnr Reseller API
  slug: winnr-app-reseller-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: Team user management (account members with dashboard access)
  name: Winnr Team Users API
  slug: winnr-app-team-users-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: API token management
  name: Winnr Tokens API
  slug: winnr-app-tokens-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: File upload presigning for email attachments
  name: Winnr Uploads API
  slug: winnr-app-uploads-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: The Warming API from Winnr, for warming.
  name: Winnr Warming API
  slug: winnr-app-warming-api
- baseURL: https://api.winnr.app
  baseurl_source: declared
  description: 'Outbound webhook endpoints. Register HTTPS URLs to receive signed event notifications (message relays, inbox activity, domain and mailbox lifecycle). Maximum 10 endpoints per account. Event payloads, '
  name: Winnr Webhooks API
  slug: winnr-app-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Winnr App Webhooks
  slug: winnr-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/winnr-app/capabilities/winnr-app-capability-edges.yml
  title: Winnr Business Capability Map
  type: CapabilityMap
  url: capabilities/winnr-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/winnr-app/agentic-access/winnr-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/winnr-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/winnr-app/rate-limits/winnr-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/winnr-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/winnr-app/plans/winnr-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/winnr-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/winnr-app/rules/winnr-app-rules.yml
  title: ''
  type: Spectral
  url: rules/winnr-app-rules.yml
- group: design
  href: https://artifacts.apis.io/winnr-app/json-ld/winnr-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/winnr-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/winnr-app/vocabulary/winnr-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/winnr-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/winnr-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/winnr-app/asyncapi/winnr-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/winnr-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/winnr-app/data-model/winnr-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/winnr-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/winnr-app/changelog/winnr-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/winnr-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/winnr-app/authentication/winnr-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/winnr-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/winnr-app/errors/winnr-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/winnr-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/winnr-app/conformance/winnr-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/winnr-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/winnr-app/llms/winnr-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/winnr-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/winnr-app/well-known/winnr-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/winnr-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/winnr-app/hosts/winnr-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/winnr-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/winnr-app/vendors/winnr-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/winnr-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://winnr.app/terms-of-service.html
- group: operate
  title: ''
  type: Support
  url: https://winnr.app/help/index.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://winnr.app/privacy-policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://winnr.app/pricing.html
- group: start
  title: ''
  type: Login
  url: https://app.winnr.app/login
- group: company
  title: ''
  type: Blog
  url: https://winnr.app/blog/tlds_article.html
- group: start
  title: ''
  type: GettingStarted
  url: https://winnr.app/blog/cold-email-dns-setup-checklist.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.winnr.app</code
- group: docs
  title: ''
  type: APIReference
  url: https://app.winnr.app/docs
- group: auth
  href: https://artifacts.apis.io/winnr-app/security/winnr-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winnr-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://winnr.app/
created: '2026-11-28'
description: Winnr provides a cold‑email infrastructure platform that offers pre‑warmed mailboxes, domain purchasing, automatic DKIM/SPF/DMARC setup, and a full REST API for sending and managing email campaigns. It targets entrepreneurs, agencies and businesses needing reliable outbound email at scale, with plans starting at $69 per month for 50 mailboxes and optional dedicated IPs.
image: https://winnr.app/images/og/home.jpg
json_schemas:
- name: AccountResponse
  property_count: 2
  slug: winnr-app-account-response
- name: EmailUserCreateAccepted
  property_count: 2
  slug: winnr-app-email-user-create-accepted
- name: PrewarmedDomainDetailResponse
  property_count: 2
  slug: winnr-app-prewarmed-domain-detail-response
- name: PurchaseDomainsRequest
  property_count: 2
  slug: winnr-app-purchase-domains-request
- name: SendEmailRequest
  property_count: 10
  slug: winnr-app-send-email-request
- name: Webhook
  property_count: 14
  slug: winnr-app-webhook
jsonld:
- class_count: 80
  name: Winnr App Context
  property_count: 181
  slug: winnr-app-context
layout: provider
modified: '2026-11-28'
name: Winnr
nav: Providers
network: true
overview: 'Winnr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Brand API, Domains API, and 14 more. Tagged areas include Cold Email, SMTP, Software-as-a-Service, and Marketing.


  The Winnr catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Winnr''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: Winnr Plans Pricing
  plan_count: 2
  slug: winnr-app-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Winnr Rate Limits
  slug: winnr-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Winnr API Rules
  rule_count: 59
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 8
  slug: winnr-app-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.12
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.2
    catalog_earned_first_party: 20.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 72.9
    developer_ergonomics: 43.6
    discoverability: 64.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Winnr Authentication
  slug: winnr-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Winnr Domain Security
  slug: winnr-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: winnr-app-create-and-test-webhook
  slug: winnr-app-create-and-test-webhook
  url: https://artifacts.apis.io/winnr-app/skills/winnr-app-create-and-test-webhook.md
- name: winnr-app-export-email-users
  slug: winnr-app-export-email-users
  url: https://artifacts.apis.io/winnr-app/skills/winnr-app-export-email-users.md
- name: winnr-app-manage-tokens
  slug: winnr-app-manage-tokens
  url: https://artifacts.apis.io/winnr-app/skills/winnr-app-manage-tokens.md
slug: winnr-app
tags:
- Cold Email
- SMTP
- Software-as-a-Service
- Marketing
website: https://winnr.app/
---
