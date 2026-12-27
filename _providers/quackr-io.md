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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Quackr Agentic Access
  operation_count: 36
  slug: quackr-io-agentic-access
  summary_line: 36 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Read the account balance and look up recent purchase and renewal orders, including delivery progress for numbers still being fulfilled.
  name: Quackr Account API
  slug: quackr-io-account-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Check how many phone numbers are in stock for a country, rental length and carrier before buying.
  name: Quackr Inventory API
  slug: quackr-io-inventory-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Rent, renew and read messages on numbers dedicated to a single service, such as WhatsApp, Telegram or Google. Cancellation details are shown to enterprise accounts only.
  name: Quackr Per-Service Numbers API
  slug: quackr-io-per-service-numbers-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Price, purchase, renew and manage private phone numbers that work with any service, and read the SMS they receive. Cancellation details are shown to enterprise accounts only.
  name: Quackr Phone Numbers (Unlimited) API
  slug: quackr-io-phone-numbers-unlimited-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: 'Create extra residential proxy logins with their own data and usage stats, for example one per customer. For enterprise accounts: the public reference lists each operation but hides request and respon'
  name: Quackr Proxy Sub-users API
  slug: quackr-io-proxy-sub-users-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Buy residential proxy data by the GB from the account balance and read the proxy login. Unused data never expires.
  name: Quackr Residential Proxies API
  slug: quackr-io-residential-proxies-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Create, list and revoke public links to the messages of one rented number, so a reseller can pass codes to a customer without an API key.
  name: Quackr Share Links API
  slug: quackr-io-share-links-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Create, fund, freeze and inspect virtual cards paid from the account balance. The public reference lists each operation but shows request and response details to enterprise accounts only.
  name: Quackr Virtual Cards API
  slug: quackr-io-virtual-cards-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Set and read the HTTPS URL that receives a POST each time an SMS arrives on a rented number.
  name: Quackr Webhooks API
  slug: quackr-io-webhooks-api
- description: Hosted MCP server that lets an AI agent check prices and stock, rent a phone number from the account balance, and read the SMS it receives. Sign in with OAuth or send an MCP API key.
  name: Quackr MCP Server
  slug: quackr-io-mcp-server
artifact_total: 24
asyncapis:
- description: ''
  name: Quackr Io Webhooks
  slug: quackr-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/quackr-io/rate-limits/quackr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quackr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quackr-io/plans/quackr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quackr-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quackr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/asyncapi/quackr-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quackr-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/conventions/quackr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quackr-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://quackr.io/id/security
- group: auth
  href: https://artifacts.apis.io/quackr-io/scopes/quackr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/quackr-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://quackr.io/terms
- group: design
  href: https://artifacts.apis.io/quackr-io/lifecycle/quackr-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quackr-io-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/quackr-io/well-known/quackr-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quackr-io-security.txt
- group: agent
  href: https://artifacts.apis.io/quackr-io/well-known/quackr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quackr-io-well-known.yml
- group: build
  href: https://artifacts.apis.io/quackr-io/integrations/quackr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quackr-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/quackr-io/packages/quackr-io-packages.yml
  title: ''
  type: SDKs
  url: packages/quackr-io-packages.yml
- group: build
  href: https://artifacts.apis.io/quackr-io/packages/quackr-io-packages.yml
  title: ''
  type: Packages
  url: packages/quackr-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/quackr-io/security/quackr-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quackr-io-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/quackr-io/capabilities/quackr-io-capability-edges.yml
  title: Quackr Business Capability Map
  type: X-CapabilityMap
  url: capabilities/quackr-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quackr-io/agentic-access/quackr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quackr-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/rules/quackr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/quackr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/vocabulary/quackr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quackr-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/errors/quackr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quackr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/conformance/quackr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quackr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quackr-io/llms/quackr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quackr-io-llms.txt
- group: other
  href: https://artifacts.apis.io/quackr-io/hosts/quackr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quackr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/quackr-io/vendors/quackr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quackr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quackr-io/authentication/quackr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quackr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quackr-io/security/quackr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quackr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quackr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api.quackr.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.quackr.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://quackr.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://quackr.io/ai-agent-phone-number/setup
- group: commercial
  title: ''
  type: Pricing
  url: https://quackr.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://quackr.io/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://quackr.io/receive-sms-help-guide
- group: operate
  title: ''
  type: FAQ
  url: https://quackr.io/faq
- group: company
  title: ''
  type: Blog
  url: https://quackr.io/blog
- group: start
  title: ''
  type: Login
  url: https://quackr.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quackr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quackr.io/privacy-policy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/quackr-mcp/quackr-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://quackr.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://quackr.io/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://quackr.io/acceptable-use
created: '2026-11-22'
description: 'Quackr sells private and temporary phone numbers for SMS verification: free shared numbers, private non-VoIP rentals, and cheaper numbers tied to one service such as WhatsApp or Telegram. It also offers virtual cards, residential proxies, travel eSIMs, and Quackr ID, a privacy subscription with a number, alias email and password manager. Developers get a REST API for buying numbers and reading codes, SMS webhooks, and an MCP server so AI agents can rent and read a number.'
image: https://quackr.io/assets/icons/icon-384x384.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.quackr.io requiring OAuth; 6 tools listed.
  name: Quackr MCP Server
  slug: quackr-mcp-server
modified: '2026-12-25'
name: Quackr
nav: Providers
network: true
overview: 'Quackr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Inventory API, Per-Service Numbers API, and 7 more. Tagged areas include Communications, Privacy, Virtual Numbers, Telephony, and SMS.


  The Quackr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Quackr''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, FAQ, and 36 more developer resources.'
plans:
- name: Quackr Plans Pricing
  plan_count: 14
  slug: quackr-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Quackr Rate Limits
  slug: quackr-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Quackr API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: quackr-io-rules
scopes:
- name: Quackr Scopes
  scope_count: 2
  slug: quackr-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.39
      facet: regulatory
      mean: 20.4
      score: 43.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.89
  coverage:
    artifact_dirs: 26
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 38.6
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 55.1
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 43.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Quackr Authentication
  slug: quackr-io-authentication
  summary_line: apiKey/oauth2/http · 3 schemes
- kind: domain-security
  name: Quackr Domain Security
  slug: quackr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quackr Vulnerability Disclosure
  slug: quackr-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: quackr-buy-proxy-data
  slug: quackr-buy-proxy-data
  url: https://artifacts.apis.io/quackr-io/skills/quackr-buy-proxy-data.md
- name: quackr-deliver-sms
  slug: quackr-deliver-sms
  url: https://artifacts.apis.io/quackr-io/skills/quackr-deliver-sms.md
- name: quackr-rent-number-read-sms
  slug: quackr-rent-number-read-sms
  url: https://artifacts.apis.io/quackr-io/skills/quackr-rent-number-read-sms.md
- name: quackr-rent-per-service-number
  slug: quackr-rent-per-service-number
  url: https://artifacts.apis.io/quackr-io/skills/quackr-rent-per-service-number.md
slug: quackr-io
tags:
- Communications
- Privacy
- Virtual Numbers
- Telephony
- SMS
- Virtual Cards
- Proxies
website: https://quackr.io/
---
