---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Ualá Agentic Access
  operation_count: 5
  slug: ual-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 2
apis:
- baseURL: https://checkout.developers.ar.ua.la/v2/api
  baseurl_source: declared
  description: The Authentication API from Ualá — 1 operation(s) for authentication.
  name: Ualá Authentication API
  slug: ual-authentication-api
- baseURL: https://checkout.developers.ar.ua.la/v2/api
  baseurl_source: declared
  description: Payment orders (checkout)
  name: Ualá Orders API
  slug: ual-orders-api
- baseURL: https://checkout.developers.ar.ua.la/v2/api
  baseurl_source: declared
  description: Refunds of approved orders
  name: Ualá Refunds API
  slug: ual-refunds-api
- baseURL: https://checkout.developers.ar.ua.la/v2/api
  baseurl_source: declared
  description: The Ualá Bis API Cobros Online V2 API from Ualá — 0 operation(s) for ualá bis api cobros online v2.
  name: Ualá Bis API Cobros Online V2 API
  slug: ual-ual-bis-api-cobros-online-v2-api
artifact_total: 14
asyncapis:
- description: ''
  name: Ual Webhooks
  slug: ual-webhooks
collections:
- collection_type: open
  name: Ualá Bis API v2 Authentication API
  slug: open-ual-authentication-api
- collection_type: open
  name: Ualá Bis API v2 Authentication Orders API
  slug: open-ual-orders-api
- collection_type: open
  name: Ualá Bis API v2 Authentication Refunds API
  slug: open-ual-refunds-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.uala.com.ar/aula-uala/blog
- group: other
  href: https://artifacts.apis.io/ual/overlays/ual-bis-auth-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ual-bis-auth-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ual/agentic-access/ual-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ual-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.uala.com.ar/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ualabis.com.ar/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ualabis.com.ar/v2
- group: docs
  title: ''
  type: APIReference
  url: https://developers.ualabis.com.ar/v2
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ualabis.com.ar/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Uala-Developers
- group: company
  title: ''
  type: Blog
  url: https://blog.uala.com.ar/
- group: operate
  title: ''
  type: Support
  url: https://www.uala.com.ar/preguntas-frecuentes
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uala.com.ar/costos
- group: start
  title: ''
  type: Login
  url: https://web.ualabis.com.ar/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uala.com.ar/cgu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uala.com.ar/privacidad
- group: operate
  href: https://artifacts.apis.io/ual/changelog/ual-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ual-changelog.yml
- group: design
  href: https://artifacts.apis.io/ual/asyncapi/ual-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ual-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ual/errors/ual-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ual-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ual/conventions/ual-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ual-conventions.yml
- group: start
  href: https://artifacts.apis.io/ual/sandbox/ual-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ual-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ual/lifecycle/ual-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ual-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ual/conformance/ual-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ual-conformance.yml
- group: build
  href: https://artifacts.apis.io/ual/packages/ual-packages.yml
  title: ''
  type: Packages
  url: packages/ual-packages.yml
- group: build
  href: https://artifacts.apis.io/ual/packages/ual-packages.yml
  title: ''
  type: SDKs
  url: packages/ual-packages.yml
- group: agent
  href: https://artifacts.apis.io/ual/mcp/ual-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ual-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ual/llms/ual-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ual-llms.txt
- group: agent
  href: https://artifacts.apis.io/ual/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ual/data-model/ual-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ual-data-model.yml
- group: design
  href: https://artifacts.apis.io/ual/components/ual-components.yml
  title: ''
  type: Components
  url: components/ual-components.yml
- group: auth
  href: https://artifacts.apis.io/ual/authentication/ual-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ual-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ual/security/ual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ual-domain-security.yml
- group: other
  href: https://artifacts.apis.io/ual/eligibility/ual-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ual-eligibility.yml
created: '2026-07-17'
description: Ualá is a Latin American fintech founded in Argentina in 2017 by Pierpaolo Barbieri, offering a neobank super-app (prepaid and credit cards, savings, investments, loans, insurance) in Argentina and Mexico, where it operates as Ualá ABC through the acquired ABC Capital bank. Its merchant arm, Ualá Bis, provides payments acceptance — link de pago, POS, e-commerce plugins, and the API Cobros Online v2, a checkout API with hosted payment links, order retrieval and listing, refunds, and webhook status notifications, documented at developers.ualabis.com.ar with official Node.js and PHP SDKs.
image: https://developers.ualabis.com.ar/logo-large.png
layout: provider
modified: '2026-10-06'
name: Ualá
nav: Providers
network: true
overview: 'Ualá publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Orders API, Refunds API, and 1 more. Tagged areas include Company, Fintech, Payments, Banking, and Neobank.


  The Ualá catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ualá''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, changelog, and 25 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Ualá API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: ual-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 20.4
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 22.9
    developer_ergonomics: 69.2
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ual/ual-2026-08-17T082515.png
security:
- kind: authentication
  name: Ualá Authentication
  slug: ual-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ualá Domain Security
  slug: ual-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create a Ualá Bis checkout order and track it to approval
  slug: ual-create-checkout-order
  url: https://artifacts.apis.io/ual/skills/ual-create-checkout-order.md
- name: Refund a Ualá Bis order and confirm the result
  slug: ual-refund-order
  url: https://artifacts.apis.io/ual/skills/ual-refund-order.md
slug: ual
tags:
- Company
- Fintech
- Payments
- Banking
- Neobank
- Checkout
- E-Commerce
- Argentina
- Mexico
website: https://www.uala.com.ar/
---
