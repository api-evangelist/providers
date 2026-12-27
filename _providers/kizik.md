---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kizik's Universal Commerce Protocol surface, exposed over MCP at https://kizik.com/api/ucp/mcp. An unauthenticated tools/list returns thirteen tools covering catalog search and lookup, cart create/upd
  name: Kizik Agent Commerce API (UCP / MCP)
  slug: kizik-agent-commerce-api-ucp-mcp
- description: 'The read-only JSON product surface of the Kizik Shopify storefront, documented for agents in https://kizik.com/llms.txt: /products.json, /collections/{handle}/products.json, /products/{handle}.json an'
  name: Kizik Storefront Product Data
  slug: kizik-storefront-product-data
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/kizik/rate-limits/kizik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kizik-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://kizik.com/blogs/news.atom
- group: auth
  href: https://artifacts.apis.io/kizik/security/kizik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kizik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kizik.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kizik.com/agents.md
- group: agent
  href: https://artifacts.apis.io/kizik/llms/kizik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kizik-llms.txt
- group: agent
  href: https://artifacts.apis.io/kizik/well-known/kizik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kizik-well-known.yml
- group: design
  href: https://artifacts.apis.io/kizik/conventions/kizik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kizik-conventions.yml
- group: design
  href: https://artifacts.apis.io/kizik/conventions/kizik-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kizik-conventions.yml
- group: design
  href: https://artifacts.apis.io/kizik/conformance/kizik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kizik-conformance.yml
- group: design
  href: https://artifacts.apis.io/kizik/lifecycle/kizik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kizik-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kizik/data-model/kizik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kizik-data-model.yml
- group: agent
  href: https://artifacts.apis.io/kizik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/kizik/plans/kizik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kizik-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://kizik.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://kizik.com/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://kizik.com/pages/faqs
- group: start
  title: ''
  type: SignUp
  url: https://kizik.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kizik.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kizik.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/kizik/terms/kizik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kizik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kizik/privacy/kizik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kizik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kizik/eligibility/kizik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kizik-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kizik/ai-preferences/kizik-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kizik-ai-preferences.yml
created: '2026-08-23'
description: 'Kizik is the hands-free footwear company founded in Alpine, Utah, built on the patented Cage and Inner Cage step-in technology that lets a wearer put on a shoe without bending down, tying, or using their hands. Kizik sells direct-to-consumer at kizik.com across men''s, women''s and kids'' lines, and licenses its hands-free technology to other footwear brands. Kizik has no traditional developer program, but it operates a real, publicly reachable agent commerce surface: its Shopify storefront serves an agent instruction document at /agents.md and /llms.txt, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and an unauthenticated MCP endpoint at /api/ucp/mcp exposing thirteen catalog, cart, checkout and order tools with full JSON Schema inputs. Customer identity is OpenID Connect, discoverable at /.well-known/openid-configuration.'
image: https://kizik.com/cdn/shop/files/social-image-athens-2-soft-chambray.jpg?v=1738684971&width=2048
layout: provider
mcp_servers:
- description: Kizik's Universal Commerce Protocol (UCP) shopping service, exposed over MCP on Kizik's own domain. An unauthenticated JSON-RPC tools/list returns 13 tools with full JSON Schema 2020-12 inputSchemas c
  name: Kizik UCP Commerce MCP Server
  slug: kizik-ucp-commerce-mcp-server
modified: '2026-10-06'
name: Kizik
nav: Providers
network: true
overview: 'Kizik is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Footwear, and Consumer Goods.


  Kizik''s developer surface includes documentation, engineering blog, support, signup flow, and 20 more developer resources.'
plans:
- name: Kizik Plans Pricing
  plan_count: 0
  slug: kizik-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Kizik Rate Limits
  slug: kizik-rate-limits
scopes:
- name: Kizik Scopes
  scope_count: 4
  slug: kizik-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 22.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.14
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 25.1
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kizik/kizik-2026-09-02T150105.png
security:
- kind: authentication
  name: Kizik Authentication
  slug: kizik-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Kizik Domain Security
  slug: kizik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: kizik-catalog-search
  slug: kizik-catalog-search
  url: https://artifacts.apis.io/kizik/skills/kizik-catalog-search.md
- name: kizik-guided-purchase
  slug: kizik-guided-purchase
  url: https://artifacts.apis.io/kizik/skills/kizik-guided-purchase.md
slug: kizik
tags:
- Company
- Retail
- E-Commerce
- Footwear
- Consumer Goods
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
- Direct to Consumer
website: https://kizik.com/
---
