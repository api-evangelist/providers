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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-11-28'
api_count: 2
apis:
- description: 'Shippingbo''s primary REST/JSON API for managing the full e-commerce logistics lifecycle: orders, order items, products, stocks, customers, shipments, sources, and warehouse pickings. Documentation is '
  name: Shippingbo API
  slug: shippingbo-api
- description: Dedicated Transport Management System API for multi-carrier shipment execution. Supports carrier selection rules, label generation, tracking, and post-shipment customer notifications across 40+ pre-in
  name: Shippingbo TMS API
  slug: shippingbo-tms-api
artifact_total: 19
common:
- group: auth
  href: https://artifacts.apis.io/shippingbo/security/shippingbo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippingbo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shippingbo.com
- group: company
  title: ''
  type: WebsiteEN
  url: https://www.shippingbo.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.shippingbo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shippingbo.com/docs/api/i15i5zn8ewpo0-introduction
- group: auth
  title: ''
  type: AuthorizationServer
  url: https://oauth.shippingbo.com/
- group: other
  title: ''
  type: APIOverview
  url: https://www.shippingbo.com/en/e-commerce/api-e-commerce-connect-automate-and-expand-your-logistics/
- group: other
  title: ''
  type: APIPage
  url: https://go.shippingbo.com/fr/api
- group: other
  title: ''
  type: Product
  url: https://www.shippingbo.com/en/produits/
- group: other
  title: ''
  type: OMS
  url: https://www.shippingbo.com/en/produits/oms/
- group: other
  title: ''
  type: WMS
  url: https://www.shippingbo.com/en/produits/wms/
- group: other
  title: ''
  type: TMS
  url: https://www.shippingbo.com/en/produits/tms/
- group: other
  title: ''
  type: Carriers
  url: https://www.shippingbo.com/en/integrations/transporteurs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shippingbo.com/en/tarifs/
- group: other
  title: ''
  type: Customers
  url: https://www.shippingbo.com/en/clients/
- group: company
  title: ''
  type: Blog
  url: https://www.shippingbo.com/en/blog/
- group: other
  title: ''
  type: Company
  url: https://www.shippingbo.com/en/qui-sommes-nous/
- group: operate
  title: ''
  type: Contact
  url: https://www.shippingbo.com/en/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.shippingbo.com/en/rejoignez-nous/
- group: company
  title: ''
  type: LinkedIn
  url: https://fr.linkedin.com/company/shippingbo-fr
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/shippingbo
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@shippingbo
created: '2026-05-25'
description: Shippingbo is a Toulouse, France-based e-commerce logistics SaaS founded in 2016 by Marc Hericher and Romain Parent. The platform unifies an Order Management System (OMS), Warehouse Management System (WMS), and Transport Management System (TMS) behind a single REST API so that merchants, DNVBs, 3PLs, wholesalers, manufacturers, and marketplaces can centralize multi-channel orders, pilot warehouse picking and packing, and execute multi-carrier shipments from one back office. Shippingbo claims 5,000+ active users, 80 million orders, and EUR 5 billion in merchandise handled in 2024, with 2,500+ warehouses equipped across France and Europe. The Shippingbo Developer Portal (powered by Stoplight) exposes a public REST/JSON API covering orders, products, stocks, shipments, customers, pickings, and source connectors, secured by OAuth 2.0 through the oauth.shippingbo.com authorization server. Shippingbo additionally offers a dedicated TMS API for multi-carrier label generation and a
  webhook channel for order state changes, stock changes, and shipment events. Reported developer-facing scale includes 500+ developers, 10+ million orders processed through the APIs, 500+ million webhook deliveries, and 40+ pre-integrated carriers. Shippingbo is a French Tech company backed by IRDI Capital Investissement and GSO Innovation.
features:
- Multi-channel order centralization across e-commerce sites, marketplaces, and private sales
- Real-time inventory across multiple warehouses with platform-specific stock rules
- Guided WMS picking and packing sessions with PDA / barcode-scanner support
- Multi-carrier TMS with 40+ pre-integrated French and European carriers
- Automated carrier selection rules based on weight, destination, service, and cost
- Customer notifications and branded post-purchase tracking
- Returns management
- REST/JSON API (Stoplight-hosted developer portal)
- OAuth 2.0 authentication via oauth.shippingbo.com
- Webhooks for order state changes, stock changes, and shipment events
- Dedicated TMS API usable standalone or with the full platform
- Source connectors for CMS, marketplaces, and ERPs
- 3PL mode for logistics providers operating on behalf of multiple merchants
- Reported scale: 80M+ orders and EUR 5B merchandise handled in 2024
- Reported developer scale: 500+ developers, 10M+ orders, 500M+ webhooks
- 2,500+ warehouses equipped across France and Europe
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shippingbo.png
layout: provider
modified: '2026-05-25'
name: Shippingbo
nav: Providers
network: true
overview: 'Shippingbo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, Logistics, E-Commerce, Order Management, and Warehouse Management.


  Shippingbo''s developer surface includes documentation, pricing, engineering blog, YouTube channel, and 18 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 20.4
      score: 5.0
      weight: 0.15
    base: 12.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shippingbo/shippingbo-2026-06-20T193820.png
security:
- kind: domain-security
  name: Shippingbo Domain Security
  slug: shippingbo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shippingbo
tags:
- Shipping
- Logistics
- E-Commerce
- Order Management
- Warehouse Management
- Transport Management
- OMS
- WMS
- TMS
- Multi-Carrier
- Fulfillment
- 3PL
- Marketplace
- Webhook
- OAuth
- Software-as-a-Service
- France
- French Tech
- Authentication
website: https://www.shippingbo.com
---
