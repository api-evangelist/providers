---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/revie/security/revie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revie.lat
- group: commercial
  title: ''
  type: Pricing
  url: https://revie.lat/planes
- group: company
  title: ''
  type: Blog
  url: https://revie.lat/blog/ecommerce
- group: operate
  title: ''
  type: HelpCenter
  url: https://revie.lat/centro-de-ayuda
- group: docs
  title: ''
  type: Documentation
  url: https://help.revie.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revie.lat/aviso-de-privacidad
- group: start
  title: ''
  type: SignUp
  url: https://apps.shopify.com/revie
- group: start
  title: ''
  type: Login
  url: https://app.revie.lat/
- group: commercial
  href: https://artifacts.apis.io/revie/plans/revie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revie-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/revie/components/revie-components.yml
  title: ''
  type: Components
  url: components/revie-components.yml
- group: agent
  href: https://artifacts.apis.io/revie/llms/revie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revie-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revieio
- group: other
  href: https://artifacts.apis.io/revie/privacy/revie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revie-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: Revie ships only end-user storefront apps for Shopify, Tiendanube and VTEX — there is no developer portal, no API reference, no SDK and no GitHub organisation, and the one API host that exists (api.revie.lat) is the private AWS API Gateway backend for the app.revie.lat dashboard, named in the SPA's own config.js and answering every path with 403 "Missing Authentication Token".
  evidence:
  - status: 403
    url: https://api.revie.lat/openapi.json
  - status: 404
    url: https://www.revie.lat/openapi.json
  - status: 404
    url: https://help.revie.ai/openapi.json
  - status: 404
    url: https://www.revie.lat/llms.txt
  - status: 404
    url: https://www.revie.lat/.well-known/agent-card.json
  - status: 200
    url: https://app.revie.lat/config/config.js
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Revie is an AI-powered customer review collection and WhatsApp marketing automation platform for e-commerce businesses, with a focus on the Latin American market. It requests and collects product reviews over WhatsApp (in text, photo, video, and voice-note formats) after a purchase, then applies AI sentiment analysis and keyword grouping to surface customer feedback in a dashboard. Revie also powers WhatsApp marketing campaigns, customer segmentation, and discount incentives, and integrates with Shopify, Tienda Nube, and VTEX storefronts. The company exposes no public developer API or SDK; its product is delivered as installable storefront apps.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revie.png
layout: provider
modified: '2026-08-13'
name: Revie
nav: Providers
network: true
overview: 'Revie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reviews, WhatsApp, Marketing, and E-Commerce.


  Revie''s developer surface includes pricing, engineering blog, documentation, signup flow, and 10 more developer resources.'
plans:
- name: Revie Plans Pricing
  plan_count: 7
  slug: revie-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 19.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revie/revie-2026-09-02T153715.png
security:
- kind: domain-security
  name: Revie Domain Security
  slug: revie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revie
tags:
- Company
- Reviews
- WhatsApp
- Marketing
- E-Commerce
- Customer Experience
- Messaging
- Artificial Intelligence
- Shopify
- Latin America
website: https://revie.lat
---
