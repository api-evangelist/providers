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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Swipefast API providing checkout, product, order, and analytics endpoints.
  name: Swipefast API
  slug: swipefast-api
- baseURL: https://swipefast.io
  baseurl_source: declared
  description: 'Sell, read your numbers, and automate your funnels. Authenticate every request with your key from Settings: `Authorization: Bearer sf_live_…`'
  name: Swipefast API Developers API
  slug: swipefast-api-developers-api
artifact_total: 7
asyncapis:
- description: ''
  name: Swipefast Io Webhooks
  slug: swipefast-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/swipefast-io/plans/swipefast-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swipefast-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/swipefast-io/rules/swipefast-io-rules.yml
  title: ''
  type: Spectral
  url: rules/swipefast-io-rules.yml
- group: design
  href: https://artifacts.apis.io/swipefast-io/vocabulary/swipefast-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swipefast-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swipefast-io/asyncapi/swipefast-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/swipefast-io-webhooks.yml
- group: build
  href: https://artifacts.apis.io/swipefast-io/cli/swipefast-io-cli.yml
  title: ''
  type: CLI
  url: cli/swipefast-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/swipefast-io/authentication/swipefast-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swipefast-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/swipefast-io/errors/swipefast-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swipefast-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swipefast-io/conformance/swipefast-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swipefast-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swipefast-io/llms/swipefast-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swipefast-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/swipefast-io/well-known/swipefast-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swipefast-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/swipefast-io/hosts/swipefast-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swipefast-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/swipefast-io/vendors/swipefast-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swipefast-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swipefast.io/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://swipefast.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://swipefast.io/status
- group: operate
  title: ''
  type: Roadmap
  url: https://swipefast.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swipefast.io/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://swipefast.io/pricing
- group: start
  title: ''
  type: Login
  url: https://swipefast.io/login
- group: company
  title: ''
  type: Blog
  url: https://swipefast.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://swipefast.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://swipefast.io/developers/api
- group: auth
  href: https://artifacts.apis.io/swipefast-io/security/swipefast-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swipefast-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swipefast.io/
created: '2026-11-25'
description: Swipefast provides an AI‑driven checkout platform that automates sales funnels. Users connect AI agents like Claude, ChatGPT, or Gemini to build, customize, and run checkout pages with upsells, order bumps, and subscription management, all on a free‑trial basis. The service integrates with popular tools such as Stripe, PayPal, Zapier, n8n, and Make, offering multilingual support and a developer portal for API access.
image: https://swipefast.io/social-card.png
layout: provider
modified: '2026-11-25'
name: Swipefast
nav: Providers
network: true
overview: 'Swipefast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API Developers API, and 1 more. Tagged areas include Checkout, AI Agents, Creator Tools, Sales Automation, and Digital Products.


  The Swipefast catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Swipefast''s developer surface includes CLI, authentication, support, pricing, engineering blog, getting-started guide, API reference, and 17 more developer resources.'
plans:
- name: Swipefast Plans Pricing
  plan_count: 3
  slug: swipefast-io-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Swipefast API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: swipefast-io-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.8
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Swipefast Authentication
  slug: swipefast-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Swipefast Domain Security
  slug: swipefast-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swipefast-io
tags:
- Checkout
- AI Agents
- Creator Tools
- Sales Automation
- Digital Products
- Subscription
- Payments
website: https://swipefast.io/
---
