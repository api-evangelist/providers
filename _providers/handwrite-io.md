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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 21.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Handwrite IO Agentic Access
  operation_count: 4
  slug: handwrite-io-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.handwrite.io/v1
  baseurl_source: declared
  description: Available handwriting styles
  name: Handwrite IO Handwriting API
  phrasing_intents:
  - id: getHandwritings
    intent: List handwriting styles
    question: What handwriting styles can I use for notes?
  phrasing_ops: 1
  slug: handwrite-io-handwriting-api
- baseURL: https://api.handwrite.io/v1
  baseurl_source: declared
  description: Order tracking and status
  name: Handwrite IO Orders API
  phrasing_intents:
  - id: getOrder
    intent: Get a handwritten order
    question: What is the status of a handwritten order?
  phrasing_ops: 1
  slug: handwrite-io-orders-api
- baseURL: https://api.handwrite.io/v1
  baseurl_source: declared
  description: Send handwritten notes
  name: Handwrite IO Send API
  phrasing_intents:
  - id: sendLetter
    intent: Send handwritten letters
    question: How do I send a batch of personalized handwritten letters?
  phrasing_ops: 1
  slug: handwrite-io-send-api
- baseURL: https://api.handwrite.io/v1
  baseurl_source: declared
  description: Available stationery and cards
  name: Handwrite IO Stationery API
  phrasing_intents:
  - id: getStationery
    intent: List available stationery and cards
    question: What kinds of stationery and cards can I send handwritten notes on?
  phrasing_ops: 1
  slug: handwrite-io-stationery-api
artifact_total: 19
collections:
- collection_type: open
  name: Handwrite IO Handwriting API
  slug: open-handwrite-io-handwriting-api
- collection_type: open
  name: Handwrite IO Handwriting Orders API
  slug: open-handwrite-io-orders-api
- collection_type: open
  name: Handwrite IO Handwriting Send API
  slug: open-handwrite-io-send-api
- collection_type: open
  name: Handwrite IO Handwriting Stationery API
  slug: open-handwrite-io-stationery-api
- collection_type: open
  name: Handwrite IO API
  slug: open-handwrite-io
common:
- group: agent
  href: https://artifacts.apis.io/handwrite-io/agentic-access/handwrite-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/handwrite-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/handwrite-io/security/handwrite-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handwrite-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/handwrite-io/authentication/handwrite-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/handwrite-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/handwrite-io/conventions/handwrite-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/handwrite-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/handwrite-io/errors/handwrite-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/handwrite-io-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/handwrite-io/rate-limits/handwrite-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/handwrite-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/handwrite-io/plans/handwrite-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/handwrite-io-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/handwrite-io/finops/handwrite-io-finops.yml
  title: ''
  type: FinOps
  url: finops/handwrite-io-finops.yml
- group: design
  href: https://artifacts.apis.io/handwrite-io/lifecycle/handwrite-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/handwrite-io-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/handwrite-io/sandbox/handwrite-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/handwrite-io-sandbox.yml
- group: design
  href: https://artifacts.apis.io/handwrite-io/data-model/handwrite-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/handwrite-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/handwrite-io/conformance/handwrite-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/handwrite-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/handwrite-io/packages/handwrite-io-packages.yml
  title: ''
  type: Packages
  url: packages/handwrite-io-packages.yml
- group: agent
  href: https://artifacts.apis.io/handwrite-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/handwrite-io/llms/handwrite-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handwrite-io-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.handwrite.io/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.handwrite.io/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.handwrite.io/#endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.handwrite.io/#getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/handwriteio
- group: operate
  title: ''
  type: Support
  url: https://www.handwrite.io/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.handwrite.io/faq
- group: company
  title: ''
  type: Blog
  url: https://www.handwrite.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.handwrite.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.handwrite.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.handwrite.io/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/handwrite
- group: company
  title: ''
  type: Website
  url: https://handwrite.io/
- group: build
  title: ''
  type: Integrations
  url: https://www.handwrite.io/integrations
created: '2024-11-14'
description: 'Handwrite is a South Carolina based direct-mail service that writes and mails real handwritten cards on demand, and exposes that fulfillment as a small REST API at https://api.handwrite.io/v1. Four operations cover the whole surface: list the handwriting styles on the account, list the stationery and card options, send a card to between one and ten US recipients (or up to 1,000 orders in a single batch request), and fetch an order to follow it from processing through written to complete and retrieve proof images of the finished card and envelope. Authentication is a single static API key sent raw in the Authorization header, prefixed test_hw for unbilled test-mode calls or live_hw for calls that actually mail and bill. Pricing is per mailed card rather than per API call, from $2.99 down to $2.45 by volume, with the card, envelope, handwriting and postage included. The API is rate limited to 60 requests per minute per key. Handwrite also ships a Zapier integration for teams
  that do not want to write code.'
finops:
- has_sources: true
  method: derived
  name: Handwrite IO Finops
  primary_unit: card
  service_category: ''
  slug: handwrite-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/handwrite-io.png
layout: provider
modified: '2026-08-13'
name: Handwrite IO
nav: Providers
network: true
overview: 'Handwrite IO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Handwriting API, Orders API, Send API, and 1 more. Tagged areas include Direct Mail, Handwritten, Handwritten Notes, Cards, and Marketing.


  The Handwrite IO catalog on APIs.io includes 1 Spectral governance ruleset.


  Handwrite IO''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, support, engineering blog, and 22 more developer resources.'
plans:
- name: Handwrite IO Plans Pricing
  plan_count: 5
  slug: handwrite-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Handwrite IO Rate Limits
  slug: handwrite-io-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Handwrite IO API Rules
  rule_count: 0
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 3
  slug: handwrite-io-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.44
  coverage:
    artifact_dirs: 32
    catalog_earned: 61.3
    catalog_earned_first_party: 20.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/handwrite-io/handwrite-io-2026-06-20T182501.png
security:
- kind: authentication
  name: Handwrite IO Authentication
  slug: handwrite-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Handwrite IO Domain Security
  slug: handwrite-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: handwrite-io-browse-options
  slug: handwrite-io-browse-options
  url: https://artifacts.apis.io/handwrite-io/skills/handwrite-io-browse-options.md
- name: handwrite-io-send-handwritten-card
  slug: handwrite-io-send-handwritten-card
  url: https://artifacts.apis.io/handwrite-io/skills/handwrite-io-send-handwritten-card.md
- name: handwrite-io-track-order
  slug: handwrite-io-track-order
  url: https://artifacts.apis.io/handwrite-io/skills/handwrite-io-track-order.md
slug: handwrite-io
tags:
- Direct Mail
- Handwritten
- Handwritten Notes
- Cards
- Marketing
- Notes
- Print
- Fulfillment
- Customer Engagement
website: https://handwrite.io/
---
