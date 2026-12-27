---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Spoofy Agentic Access
  operation_count: 54
  slug: spoofy-social-agentic-access
  summary_line: 54 operations · 33 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: Balance.
  name: Spoofy Account API
  slug: spoofy-social-account-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: Create and revoke keys. Signed-in dashboard session only — a key cannot mint keys.
  name: Spoofy API keys API
  slug: spoofy-social-api-keys-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: 'Spread an order over hours or days, start it at a set time, repeat it, split it past one order''s max, run a campaign of several steps, keep a count above a number, engage every new post of a feed, or '
  name: Spoofy Automations API
  slug: spoofy-social-automations-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: 'Put several orders together — several services, one link or several — and pay for all of them in one go. The web app’s cart: what you add here shows there, and the other way round.'
  name: Spoofy Cart API
  slug: spoofy-social-cart-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: What can be bought, for which link, at what price. No auth needed.
  name: Spoofy Catalog API
  slug: spoofy-social-catalog-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: Views on your TikTok video delivered in small steps and counted on the video's public page every 2 minutes — along your own curve (the views you want in each bucket of time; where agreed, likes on the
  name: Spoofy Delivery plans API
  slug: spoofy-social-delivery-plans-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: Top up the balance with stablecoins — USDC, USDT or USDG, on the networks that are switched on — sent to your own deposit address. 1 coin = $1. Where they are switched on, SOL on Solana and ETH on Eth
  name: Spoofy Deposits API
  slug: spoofy-social-deposits-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: This document.
  name: Spoofy Meta API
  slug: spoofy-social-meta-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: Place, read and cancel orders — one at a time, or several paid together (`/orders/batch`). Spends balance.
  name: Spoofy Orders API
  slug: spoofy-social-orders-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: 'Links you pasted or ordered for, remembered so the next order is a tap: pinned first, then the most recent. Rename, pin or hide them.'
  name: Spoofy Saved links API
  slug: spoofy-social-saved-links-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: The SMM-standard `key` + `action` endpoint.
  name: Spoofy SMM Compatible API
  slug: spoofy-social-smm-compatible-api
- baseURL: https://spoofy.social
  baseurl_source: declared
  description: Signed event delivery to your endpoint. Session only.
  name: Spoofy Webhooks API
  slug: spoofy-social-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Spoofy Social Webhooks
  slug: spoofy-social-webhooks
common:
- group: other
  href: https://artifacts.apis.io/spoofy-social/capabilities/spoofy-social-capability-edges.yml
  title: Spoofy Business Capability Map
  type: CapabilityMap
  url: capabilities/spoofy-social-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://spoofy.social/help/plans-for-new-posts
- group: agent
  href: https://artifacts.apis.io/spoofy-social/agentic-access/spoofy-social-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spoofy-social-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spoofy-social/rate-limits/spoofy-social-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spoofy-social-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spoofy-social/rules/spoofy-social-rules.yml
  title: ''
  type: Spectral
  url: rules/spoofy-social-rules.yml
- group: design
  href: https://artifacts.apis.io/spoofy-social/json-ld/spoofy-social-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spoofy-social-context.jsonld
- group: design
  href: https://artifacts.apis.io/spoofy-social/vocabulary/spoofy-social-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spoofy-social-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spoofy-social/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spoofy-social/asyncapi/spoofy-social-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spoofy-social-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spoofy-social/data-model/spoofy-social-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spoofy-social-data-model.yml
- group: design
  href: https://artifacts.apis.io/spoofy-social/conventions/spoofy-social-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spoofy-social-conventions.yml
- group: design
  href: https://artifacts.apis.io/spoofy-social/conventions/spoofy-social-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spoofy-social-conventions.yml
- group: design
  href: https://artifacts.apis.io/spoofy-social/errors/spoofy-social-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spoofy-social-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spoofy-social/conformance/spoofy-social-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spoofy-social-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spoofy-social/llms/spoofy-social-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spoofy-social-llms.txt
- group: agent
  href: https://artifacts.apis.io/spoofy-social/mcp/spoofy-social-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spoofy-social-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spoofy-social/well-known/spoofy-social-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spoofy-social-well-known.yml
- group: other
  href: https://artifacts.apis.io/spoofy-social/hosts/spoofy-social-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spoofy-social-hosts.yml
- group: other
  href: https://artifacts.apis.io/spoofy-social/vendors/spoofy-social-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spoofy-social-vendors.yml
- group: build
  href: https://artifacts.apis.io/spoofy-social/packages/spoofy-social-packages.yml
  title: ''
  type: SDKs
  url: packages/spoofy-social-packages.yml
- group: build
  href: https://artifacts.apis.io/spoofy-social/packages/spoofy-social-packages.yml
  title: ''
  type: Packages
  url: packages/spoofy-social-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://spoofy.social/help/webhooks
- group: start
  title: ''
  type: Login
  url: https://spoofy.social/signin
- group: auth
  href: https://artifacts.apis.io/spoofy-social/authentication/spoofy-social-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spoofy-social-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spoofy-social/security/spoofy-social-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spoofy-social-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spoofy.social/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spoofy.social/developers
- group: docs
  title: ''
  type: Documentation
  url: https://spoofy.social/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://spoofy.social/api/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://spoofy.social/developers#quickstart
- group: operate
  title: ''
  type: Support
  url: https://spoofy.social/help
- group: company
  title: ''
  type: Blog
  url: https://spoofy.social/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spoofy.social/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spoofy.social/privacy
created: '2026-11-25'
description: Spoofy is a social media growth platform that sells followers, likes, views, and members for profiles, posts, or channels across dozens of platforms. Users can paste a link or handle, receive a quote, and place orders to boost their online presence. The service supports platforms like YouTube, Instagram, TikTok, Facebook, X, and many others, offering automated delivery and payment via stablecoins or major cryptocurrencies.
image: https://spoofy.social/og.jpg?v=630ea31e
json_schemas:
- name: AutomationCreate
  property_count: 37
  slug: spoofy-social-automation-create
- name: Automation
  property_count: 23
  slug: spoofy-social-automation
- name: AutomationSettingsChange
  property_count: 14
  slug: spoofy-social-automation-settings-change
- name: DepositMethod
  property_count: 16
  slug: spoofy-social-deposit-method
- name: Order
  property_count: 23
  slug: spoofy-social-order
- name: Service
  property_count: 31
  slug: spoofy-social-service
jsonld:
- class_count: 39
  name: Spoofy Social Context
  property_count: 231
  slug: spoofy-social-context
layout: provider
mcp_servers:
- description: Remote MCP server at spoofy.social requiring an API key.
  name: Spoofy MCP Server
  slug: spoofy-social-mcp-yml
modified: '2026-11-25'
name: Spoofy
nav: Providers
network: true
overview: 'Spoofy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, API keys API, Automations API, and 9 more. Tagged areas include Social Media, Marketing, Growth, Automation, and Cryptocurrency.


  The Spoofy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Spoofy''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 27 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 6
  name: Spoofy Rate Limits
  slug: spoofy-social-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Spoofy API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 8
  slug: spoofy-social-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.66
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 78.3
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Spoofy Authentication
  slug: spoofy-social-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Spoofy Domain Security
  slug: spoofy-social-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: spoofy-social-cart-checkout
  slug: spoofy-social-cart-checkout
  url: https://artifacts.apis.io/spoofy-social/skills/spoofy-social-cart-checkout.md
- name: spoofy-social-create-and-pause-automation
  slug: spoofy-social-create-and-pause-automation
  url: https://artifacts.apis.io/spoofy-social/skills/spoofy-social-create-and-pause-automation.md
- name: spoofy-social-manage-webhooks
  slug: spoofy-social-manage-webhooks
  url: https://artifacts.apis.io/spoofy-social/skills/spoofy-social-manage-webhooks.md
slug: spoofy-social
tags:
- Social Media
- Marketing
- Growth
- Automation
- Cryptocurrency
website: https://spoofy.social/
---
