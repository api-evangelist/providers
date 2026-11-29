---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: The Account API from Johrh — 9 operation(s) for account.
  name: Johrh Account API
  slug: johrh-account-api
- description: The Auth API from Johrh — 4 operation(s) for auth.
  name: Johrh Auth API
  slug: johrh-auth-api
- description: The Categories API from Johrh — 3 operation(s) for categories.
  name: Johrh Categories API
  slug: johrh-categories-api
- description: The Checkout API from Johrh — 7 operation(s) for checkout.
  name: Johrh Checkout API
  slug: johrh-checkout-api
- description: The internal API from Johrh — 25 operation(s) for internal.
  name: Johrh Internal API
  slug: johrh-internal-api
- description: The Orders API from Johrh — 6 operation(s) for orders.
  name: Johrh Orders API
  slug: johrh-orders-api
- description: The Payments API from Johrh — 19 operation(s) for payments.
  name: Johrh Payments API
  slug: johrh-payments-api
- description: The Products API from Johrh — 6 operation(s) for products.
  name: Johrh Products API
  slug: johrh-products-api
- description: The redirects API from Johrh — 30 operation(s) for redirects.
  name: Johrh Redirects API
  slug: johrh-redirects-api
- description: The SSO API from Johrh — 3 operation(s) for sso.
  name: Johrh SSO API
  slug: johrh-sso-api
- description: The Storefront API from Johrh — 17 operation(s) for storefront.
  name: Johrh Storefront API
  slug: johrh-storefront-api
artifact_total: 25
collections:
- collection_type: open
  name: Vitrin Account API
  slug: open-johrh-account-api
- collection_type: open
  name: Vitrin Account Auth API
  slug: open-johrh-auth-api
- collection_type: open
  name: Vitrin Account Categories API
  slug: open-johrh-categories-api
- collection_type: open
  name: Vitrin Account Checkout API
  slug: open-johrh-checkout-api
- collection_type: open
  name: Vitrin Account internal API
  slug: open-johrh-internal-api
- collection_type: open
  name: Vitrin Account Metrics API
  slug: open-johrh-metrics-api
- collection_type: open
  name: Vitrin Account Orders API
  slug: open-johrh-orders-api
- collection_type: open
  name: Vitrin Account Payments API
  slug: open-johrh-payments-api
- collection_type: open
  name: Vitrin Account Products API
  slug: open-johrh-products-api
- collection_type: open
  name: Vitrin Account redirects API
  slug: open-johrh-redirects-api
- collection_type: open
  name: Vitrin Account SSO API
  slug: open-johrh-sso-api
- collection_type: open
  name: Vitrin Account Storefront API
  slug: open-johrh-storefront-api
common:
- group: company
  title: ''
  type: Blog
  url: https://johrh.com/blogs
- group: other
  href: https://artifacts.apis.io/johrh/capabilities/johrh-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/johrh-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://johrh.com
- group: auth
  href: https://artifacts.apis.io/johrh/security/johrh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/johrh-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/johrh/well-known/johrh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/johrh-well-known.yml
created: '2026-07-17'
description: Johrh (جوهره للعبايات, "Johrh for Abayas") is a Saudi Arabian direct-to-consumer women's fashion retailer specializing in abayas, jalabiyas, niqabs, scarves (طرح), bags, and complementary modest-wear. The brand operates an Arabic-language online storefront hosted on the Zid e-commerce platform, selling across price tiers (99 SAR, 199 SAR, and premium occasion pieces) with checkout through Saudi payment and buy-now-pay-later gateways (Tabby, Tamara, Madfu, Emkan, ZidPay, Tap, MisPay). It was surfaced as a portfolio-linked company and added to the API Evangelist network; its public web surface is served by the Zid "Vitrin" storefront application, whose OpenAPI is published at johrh.com/openapi.json.
image: https://media.zid.store/cdn-cgi/image/w=1200,h=630,q=90/https://media.zid.store/d7699e7e-9682-49b6-8cdd-fe75ff006885/d793edad-f37e-464f-b5e3-d25e87c467ec.svg
layout: provider
modified: '2026-10-06'
name: Johrh
nav: Providers
network: true
overview: 'Johrh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Auth API, Categories API, and 8 more. Tagged areas include Company, Retail, E-Commerce, Fashion, and Apparel.


  The Johrh catalog on APIs.io includes 1 Spectral governance ruleset.


  Johrh''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Johrh API Rules
  rule_count: 37
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 4
  slug: johrh-rules
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 39.8
    developer_ergonomics: 9.5
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 16.2
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 47.8
      total: 23
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/johrh/johrh-2026-07-25T223224.png
security:
- kind: domain-security
  name: Johrh Domain Security
  slug: johrh-domain-security
  summary_line: TLSv1.3
slug: johrh
tags:
- Company
- Retail
- E-Commerce
- Fashion
- Apparel
- Abaya
- Modest Wear
- Saudi Arabia
- Zid
- Storefront
website: https://johrh.com
---
