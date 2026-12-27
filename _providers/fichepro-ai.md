---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference page found but no machine‑readable contract discovered.
  name: FichePro AI API
  slug: fichepro-ai-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/fichepro-ai/plans/fichepro-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fichepro-ai-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/fichepro-ai/sandbox/fichepro-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fichepro-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fichepro-ai/security/fichepro-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fichepro-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/fichepro-ai/llms/fichepro-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fichepro-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/fichepro-ai/well-known/fichepro-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fichepro-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/fichepro-ai/well-known/fichepro-ai-fichepro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fichepro-ai-fichepro-security.txt
- group: agent
  href: https://artifacts.apis.io/fichepro-ai/well-known/fichepro-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fichepro-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fichepro-ai/hosts/fichepro-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fichepro-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fichepro-ai/vendors/fichepro-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fichepro-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fichepro.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fichepro.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fichepro.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.fichepro.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.fichepro.ai/blog
- group: auth
  href: https://artifacts.apis.io/fichepro-ai/security/fichepro-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fichepro-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fichepro-ai/security/fichepro-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fichepro-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fichepro.ai/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite API reference page.
  evidence:
  - status: 404
    url: https://www.fichepro.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FichePro AI provides AI‑generated product data sheets for e‑commerce platforms such as Shopify, Amazon, TikTok Shop, Etsy, eBay, PrestaShop and WooCommerce. The service creates SEO‑optimized titles, bullet points, full descriptions, meta tags and multilingual content in up to ten languages, offering five free sheets and paid plans up to €199. It targets merchants seeking automated, high‑quality product listings across multiple marketplaces.
layout: provider
modified: '2026-11-07'
name: FichePro AI
nav: Providers
network: true
overview: 'FichePro AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, E-Commerce, Product Generation, SEO, and Multilingual.


  FichePro AI''s developer surface includes sandbox, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: FichePro AI Plans Pricing
  plan_count: 5
  slug: fichepro-ai-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 22.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FichePro AI Domain Security
  slug: fichepro-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FichePro AI Vulnerability Disclosure
  slug: fichepro-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fichepro-ai
tags:
- Artificial Intelligence
- E-Commerce
- Product Generation
- SEO
- Multilingual
website: https://www.fichepro.ai/
---
