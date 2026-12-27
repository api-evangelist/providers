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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Goodshelf Agentic Access
  operation_count: 13
  slug: goodshelf-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 2
apis:
- description: JSON endpoint documented in Goodshelf's agent guide that returns a side-by-side comparison of 2 to 4 products (price, availability, shared specs and who each product is best for) via GET /api/compare?
  name: Goodshelf Compare API
  slug: goodshelf-compare-api
- baseURL: https://goodshelf.com/api
  baseurl_source: declared
  description: The Carts API from Goodshelf, for carts.
  name: Goodshelf Carts API
  slug: goodshelf-carts-api
- baseURL: https://goodshelf.com/api
  baseurl_source: declared
  description: The Catalog API from Goodshelf, for catalog.
  name: Goodshelf Catalog API
  slug: goodshelf-catalog-api
- baseURL: https://goodshelf.com/api
  baseurl_source: declared
  description: The Checkout Sessions API from Goodshelf, for checkout sessions.
  name: Goodshelf Checkout Sessions API
  slug: goodshelf-checkout-sessions-api
- baseURL: https://goodshelf.com/api
  baseurl_source: declared
  description: The Orders API from Goodshelf, for orders.
  name: Goodshelf Orders API
  slug: goodshelf-orders-api
artifact_total: 21
asyncapis:
- description: ''
  name: Goodshelf Webhooks
  slug: goodshelf-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/goodshelf/agentic-access/goodshelf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/goodshelf-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/goodshelf/rate-limits/goodshelf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goodshelf-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/goodshelf/rules/goodshelf-rules.yml
  title: ''
  type: Spectral
  url: rules/goodshelf-rules.yml
- group: agent
  href: https://artifacts.apis.io/goodshelf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goodshelf/asyncapi/goodshelf-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goodshelf-webhooks.yml
- group: design
  href: https://artifacts.apis.io/goodshelf/conventions/goodshelf-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/goodshelf-conventions.yml
- group: design
  href: https://artifacts.apis.io/goodshelf/conventions/goodshelf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goodshelf-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://goodshelf.com/standards#payments-security
- group: auth
  href: https://artifacts.apis.io/goodshelf/authentication/goodshelf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodshelf-authentication.yml
- group: design
  href: https://artifacts.apis.io/goodshelf/lifecycle/goodshelf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goodshelf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goodshelf/conformance/goodshelf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goodshelf-conformance.yml
- group: other
  href: https://artifacts.apis.io/goodshelf/overlays/goodshelf-ucp-shopping-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/goodshelf-ucp-shopping-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/goodshelf/llms/goodshelf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodshelf-llms.txt
- group: auth
  href: https://artifacts.apis.io/goodshelf/well-known/goodshelf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goodshelf-security.txt
- group: agent
  href: https://artifacts.apis.io/goodshelf/well-known/goodshelf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodshelf-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodshelf/hosts/goodshelf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodshelf-hosts.yml
- group: build
  href: https://artifacts.apis.io/goodshelf/integrations/goodshelf-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/goodshelf-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/goodshelf/vendors/goodshelf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodshelf-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goodshelf/security/goodshelf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/goodshelf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/goodshelf/security/goodshelf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodshelf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodshelf.com/
- group: docs
  title: ''
  type: Documentation
  url: https://goodshelf.com/agents
- group: operate
  title: ''
  type: Support
  url: https://goodshelf.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://goodshelf.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodshelf.com/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodshelf.com/policies/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/goodshelfcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goodshelfcom
created: '2026-12-16'
description: 'Goodshelf is a San Francisco online store, operated by Wildcard AI, Inc. and backed by Y Combinator, that sells evidence-backed product picks across essentials, home, electronics, beauty, apparel and hardware with no sponsored placement. The store is built to be read and used by AI shopping agents: every product page is available as Markdown and JSON, it publishes an llms.txt, an agent guide, a product feed, and supports checkout links and the Universal Commerce Protocol (UCP).'
image: https://goodshelf.com/brand/social-card.png
json_schemas:
- name: cart_response
  property_count: 0
  slug: goodshelf-cart-response
- name: catalog_get_product_request
  property_count: 0
  slug: goodshelf-catalog-get-product-request
- name: catalog_get_product_response
  property_count: 0
  slug: goodshelf-catalog-get-product-response
- name: catalog_lookup_response
  property_count: 0
  slug: goodshelf-catalog-lookup-response
- name: checkout_response
  property_count: 0
  slug: goodshelf-checkout-response
- name: order_response
  property_count: 0
  slug: goodshelf-order-response
layout: provider
modified: '2026-12-16'
name: Goodshelf
nav: Providers
network: true
overview: 'Goodshelf publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Carts API, Catalog API, Checkout Sessions API, and 2 more. Tagged areas include Company, E-Commerce, Retail, Shopping, and AI Agents.


  The Goodshelf catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Goodshelf''s developer surface includes authentication, documentation, support, and 25 more developer resources.'
plans:
- name: Goodshelf Plans Pricing
  plan_count: 0
  slug: goodshelf-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Goodshelf Rate Limits
  slug: goodshelf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Goodshelf API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: goodshelf-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 15.1
      score: 30.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.61
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.5
    catalog_earned_first_party: 12.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.1
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 56.5
    developer_ergonomics: 27.3
    discoverability: 83.9
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Goodshelf Authentication
  slug: goodshelf-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Goodshelf Domain Security
  slug: goodshelf-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Goodshelf Vulnerability Disclosure
  slug: goodshelf-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: goodshelf-agent-checkout
  slug: goodshelf-agent-checkout
  url: https://artifacts.apis.io/goodshelf/skills/goodshelf-agent-checkout.md
- name: goodshelf-find-products
  slug: goodshelf-find-products
  url: https://artifacts.apis.io/goodshelf/skills/goodshelf-find-products.md
slug: goodshelf
tags:
- Company
- E-Commerce
- Retail
- Shopping
- AI Agents
- Agentic Commerce
- Product Recommendations
- Universal Commerce Protocol
website: https://goodshelf.com/
---
