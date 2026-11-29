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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: CartAI Agentic Access
  operation_count: 26
  slug: cartai-ai-agentic-access
  summary_line: 26 operations · 18 acting
api_count: 2
apis:
- baseURL: https://api.cartai.ai
  baseurl_source: declared
  description: The Checkout API from CartAI — 4 operation(s) for checkout.
  name: CartAI Checkout API
  slug: cartai-ai-checkout-api
- baseURL: https://api.cartai.ai
  baseurl_source: declared
  description: The Checkout Estimates API from CartAI — 1 operation(s) for checkout estimates.
  name: CartAI Checkout Estimates API
  slug: cartai-ai-checkout-estimates-api
- baseURL: https://api.cartai.ai
  baseurl_source: declared
  description: The Credentials API from CartAI — 1 operation(s) for credentials.
  name: CartAI Credentials API
  slug: cartai-ai-credentials-api
- baseURL: https://api.cartai.ai
  baseurl_source: declared
  description: The Payment API from CartAI — 3 operation(s) for payment.
  name: CartAI Payment API
  slug: cartai-ai-payment-api
- baseURL: https://api.cartai.ai
  baseurl_source: declared
  description: The Product API from CartAI — 2 operation(s) for product.
  name: CartAI Product API
  slug: cartai-ai-product-api
- baseURL: https://api.cartai.ai
  baseurl_source: declared
  description: The Search Checkout API from CartAI — 1 operation(s) for search checkout.
  name: CartAI Search Checkout API
  slug: cartai-ai-search-checkout-api
artifact_total: 11
asyncapis:
- description: ''
  name: Cartai Ai Webhooks
  slug: cartai-ai-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.cartai.ai/
- group: agent
  href: https://artifacts.apis.io/cartai-ai/agentic-access/cartai-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cartai-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/rules/cartai-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cartai-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/asyncapi/cartai-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cartai-ai-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/cartai-ai/authentication/cartai-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cartai-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/errors/cartai-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cartai-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cartai-ai/conformance/cartai-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cartai-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cartai-ai/llms/cartai-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cartai-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cartai-ai/well-known/cartai-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cartai-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cartai-ai/hosts/cartai-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartai-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartai-ai/vendors/cartai-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartai-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cartai.ai/reference/getting-started-with-ease
- group: docs
  title: ''
  type: APIReference
  url: https://www.cartai.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/cartai-ai/security/cartai-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartai-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cartai.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cartai.ai/reference/
- group: company
  title: ''
  type: Blog
  url: https://www.cartai.ai/blog
- group: company
  title: ''
  type: About
  url: https://www.cartai.ai/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cartai.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cartai.ai/terms
created: '2026-11-22'
description: CartAI provides a programmatic checkout API enabling AI platforms to automate purchasing across the web. It offers browser automation, agentic payment handling, and catalog search, allowing developers to integrate real merchant transactions without building individual integrations. The service focuses on reliable, secure, and scalable checkout flows, supporting flexible workflows, tokenized payments, and compliance with merchant trust requirements.
image: https://framerusercontent.com/assets/rj32zIyR11EQviOlmHnIYume3aU.png
layout: provider
modified: '2026-11-22'
name: CartAI
nav: Providers
network: true
overview: 'CartAI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Checkout API, Checkout Estimates API, Credentials API, and 3 more. Tagged areas include Artificial Intelligence, Payments, Automation, E-Commerce, and Checkout.


  The CartAI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CartAI''s developer surface includes authentication, getting-started guide, API reference, documentation, engineering blog, and 15 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: CartAI API Rules
  rule_count: 39
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 5
  slug: cartai-ai-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 19.5
      score: 15.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 54.5
    developer_ergonomics: 52.4
    discoverability: 83.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CartAI Authentication
  slug: cartai-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CartAI Domain Security
  slug: cartai-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cartai-ai
tags:
- Artificial Intelligence
- Payments
- Automation
- E-Commerce
- Checkout
website: https://www.cartai.ai/
---
