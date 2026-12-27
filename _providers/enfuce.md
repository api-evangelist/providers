---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: Enfuce Agentic Access
  operation_count: 13
  slug: enfuce-agentic-access
  summary_line: 13 operations · 9 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.{{tenant}}.eu.live.prod.mycore.enfuce.com/issuer
  baseurl_source: declared
  description: The Authorisation Request API API from Enfuce — 1 operation(s) for authorisation request api.
  name: Enfuce Authorisation Request API
  phrasing_intents:
  - id: authPost
    intent: Request card authorisation from the issuer
    question: How do I ask the card issuer to authorise a transaction?
  phrasing_ops: 1
  slug: enfuce-authorisation-request-api-api
- baseURL: https://api.{{tenant}}.eu.live.prod.mycore.enfuce.com/issuer
  baseurl_source: declared
  description: Endpoints for creating a card
  name: Enfuce Create Card API
  phrasing_intents:
  - id: createCard
    intent: Create a card for a cardholder
    question: How do I issue a new card to a cardholder?
  phrasing_ops: 1
  slug: enfuce-create-card-api
- baseURL: https://api.{{tenant}}.eu.live.prod.mycore.enfuce.com/issuer
  baseurl_source: declared
  description: The Create PIN Control access token API from Enfuce — 1 operation(s) for create pin control access token.
  name: Enfuce Create PIN Control access token API
  phrasing_intents:
  - id: createPinControl
    intent: Request a PIN control access token for a card
    question: How do I get a token to view or change a cardholder's PIN?
  phrasing_ops: 1
  slug: enfuce-create-pin-control-access-token-api
- baseURL: https://api.{{tenant}}.eu.live.prod.mycore.enfuce.com/issuer
  baseurl_source: declared
  description: Endpoints for fetching a card
  name: Enfuce Get card API
  phrasing_intents:
  - id: getCards
    intent: List card applications for a main card
    question: Which card applications exist for a given main card?
  - id: getCard
    intent: Get a card
    question: How do I look up one card by its ID?
  - id: getCardDataControlToken
    intent: Request a control token to read card data
    question: How does a cardholder retrieve the PAN, expiry and CVV2 of a card?
  phrasing_ops: 3
  slug: enfuce-get-card-api
- baseURL: https://api.{{tenant}}.eu.live.prod.mycore.enfuce.com/issuer
  baseurl_source: declared
  description: The Get Card Payment Info API from Enfuce — 1 operation(s) for get card payment info.
  name: Enfuce Get Card Payment Info API
  phrasing_intents:
  - id: encryptCardPaymentInfo
    intent: Retrieve encrypted card details for payments
    question: How do I get a cardholder's PAN and expiry for a payment, encrypted?
  phrasing_ops: 1
  slug: enfuce-get-card-payment-info-api
- baseURL: https://api.{{tenant}}.eu.live.prod.mycore.enfuce.com/issuer
  baseurl_source: declared
  description: The Get plastic manufacturing history API from Enfuce — 1 operation(s) for get plastic manufacturing history.
  name: Enfuce Get plastic manufacturing history API
  phrasing_intents:
  - id: manufacturingHistory
    intent: Get a card's manufacturing history
    question: When was a card physically manufactured in the past?
  phrasing_ops: 1
  slug: enfuce-get-plastic-manufacturing-history-api
- baseURL: https://api.{{tenant}}.eu.live.prod.mycore.enfuce.com/issuer
  baseurl_source: declared
  description: Endpoints for updating a card
  name: Enfuce Update card API
  phrasing_intents:
  - id: patchCard
    intent: Update card details
    question: How do I change the contactless priority on a multi-application card?
  - id: replaceCard
    intent: Replace a card with a new PAN and expiry
    question: What happens to the old card when I replace it?
  - id: reissueCard
    intent: Reissue a card
    question: How do I reissue a card without replacing it?
  - id: activateCard
    intent: Activate a card
    question: How do I activate a card that is still in INITIAL status?
  - id: reorderPin
    intent: Reorder a forgotten PIN
    question: How do I send a forgotten PIN to a cardholder?
  phrasing_ops: 5
  slug: enfuce-update-card-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/enfuce/capabilities/enfuce-capability-edges.yml
  title: Enfuce Business Capability Map
  type: CapabilityMap
  url: capabilities/enfuce-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/enfuce/plans/enfuce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enfuce-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/enfuce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/enfuce/agentic-access/enfuce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/enfuce-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/enfuce/rate-limits/enfuce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/enfuce-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/enfuce/data-model/enfuce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enfuce-data-model.yml
- group: operate
  href: https://artifacts.apis.io/enfuce/changelog/enfuce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/enfuce-changelog.yml
- group: design
  href: https://artifacts.apis.io/enfuce/conventions/enfuce-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/enfuce-conventions.yml
- group: design
  href: https://artifacts.apis.io/enfuce/conventions/enfuce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/enfuce-conventions.yml
- group: design
  href: https://artifacts.apis.io/enfuce/errors/enfuce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enfuce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enfuce/conformance/enfuce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enfuce-conformance.yml
- group: other
  href: https://artifacts.apis.io/enfuce/overlays/enfuce-advanced-spend-control-v1-overlay.yml
  title: ''
  type: Overlay
  url: overlays/enfuce-advanced-spend-control-v1-overlay.yml
- group: agent
  href: https://artifacts.apis.io/enfuce/llms/enfuce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enfuce-llms.txt
- group: other
  href: https://artifacts.apis.io/enfuce/a2a/enfuce-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/enfuce-a2a.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.enfuce.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://enfuce.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://enfuce.com/who-we-are/newsroom
- group: start
  title: ''
  type: Login
  url: https://console.myedge.enfuce.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.enfuce.com/updates/release-notes
- group: auth
  href: https://artifacts.apis.io/enfuce/authentication/enfuce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enfuce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/enfuce/security/enfuce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enfuce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enfuce.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.enfuce.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.enfuce.com/payment/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.enfuce.com/guides/start-developing-with-enfuce.md
- group: company
  title: ''
  type: Blog
  url: https://enfuce.com/blog
- group: operate
  title: ''
  type: Support
  url: https://enfuce.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enfuce.com/privacy-and-data-protection
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enfuce.com/website-terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enfuce
- group: commercial
  href: https://artifacts.apis.io/enfuce/terms/enfuce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enfuce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enfuce/privacy/enfuce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enfuce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enfuce/eligibility/enfuce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enfuce-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/enfuce/data-license/enfuce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enfuce-data-license.yml
created: '2026-09-21'
description: Enfuce provides a cloud‑native, tenant‑isolated, API‑first platform for card issuing, processing, licensing, ledger, fraud & dispute management, and data analytics. It serves banks, fintechs, fleet providers and enterprises, offering real‑time decisioning at scale, modular services, and compliance with PSD3, DORA and AMLA standards.
finops:
- has_sources: true
  method: derived
  name: Enfuce Finops
  primary_unit: ''
  service_category: ''
  slug: enfuce-finops
  template: true
image: https://enfuce.com/uploads/Product-images/_1200x630_crop_center-center_82_none/resized_2552x1436.png?mtime=1788270445
layout: provider
modified: '2026-09-21'
name: Enfuce
nav: Providers
network: true
overview: 'Enfuce publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authorisation Request API, Create Card API, Create PIN Control access token API, and 4 more. Tagged areas include Company, Payments, Card Issuing, Fintech, and API Platform.


  The Enfuce catalog on APIs.io includes 1 Spectral governance ruleset.


  Enfuce''s developer surface includes changelog, pricing, authentication, documentation, API reference, getting-started guide, engineering blog, and 27 more developer resources.'
plans:
- name: Enfuce Plans Pricing
  plan_count: 0
  slug: enfuce-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Enfuce Rate Limits
  slug: enfuce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Enfuce API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 9
  slug: enfuce-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.07
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/enfuce/enfuce-2026-10-11T104207.png
security:
- kind: authentication
  name: Enfuce Authentication
  slug: enfuce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Enfuce Domain Security
  slug: enfuce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: auth
  slug: enfuce-auth
  url: https://artifacts.apis.io/enfuce/skills/enfuce-auth.md
slug: enfuce
tags:
- Company
- Payments
- Card Issuing
- Fintech
- API Platform
- A2A
website: https://enfuce.com/
---
