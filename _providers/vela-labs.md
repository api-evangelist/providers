---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- group: other
  href: https://artifacts.apis.io/vela-labs/hosts/vela-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vela-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/vela-labs/integrations/vela-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vela-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vela-labs/vendors/vela-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vela-labs-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/vela-labs/plans/vela-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vela-labs-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/vela-labs/security/vela-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vela-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://welcome.getvela.com
- group: commercial
  title: ''
  type: Pricing
  url: https://welcome.getvela.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://getvela.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getvela.ai/help/post/privacy-policy
- group: operate
  title: ''
  type: Roadmap
  url: https://getvela.com/community/wishlist
- group: operate
  title: ''
  type: FAQ
  url: https://www.getvela.com/community/faqs
- group: other
  href: https://artifacts.apis.io/vela-labs/privacy/vela-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vela-labs-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.getvela.com/mcp
  - status: 403
    url: https://welcome.getvela.com/mcp
  - status: 403
    url: https://app.getvela.com/mcp
  - status: 403
    url: https://getvela.ai/mcp
  - status: 200
    url: https://welcome.getvela.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Vela Labs, Inc. (Vela, formerly Hive) is a San Francisco company founded in 2018 by Justin Killian and Jason Abaluck that provides an AI-driven platform helping eCommerce sellers manage, optimize, and grow their businesses across multiple channels from a single account. Vela supports Etsy, Shopify, eBay, and Faire, offering bulk listing editing, AI-assisted listing creation and optimization, photo editing, and multi-channel publishing for tens of thousands of sellers. A 500 Global portfolio company that has raised $5.5M. Vela consumes the official APIs of the marketplaces it supports but publishes no public API, developer portal, or machine-readable surface of its own.
image: https://welcome.getvela.com/apple-icon.png
layout: provider
modified: '2026-07-21'
name: Vela Labs
nav: Providers
network: true
overview: 'Vela Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Sellers, Listings, and Bulk Editing.


  Vela Labs'' developer surface includes pricing, support, FAQ, and 9 more developer resources.'
plans:
- name: Vela Labs Plans Pricing
  plan_count: 6
  slug: vela-labs-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 15.1
      score: 4.7
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.18
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vela-labs/vela-labs-2026-09-02T165609.png
security:
- kind: domain-security
  name: Vela Labs Domain Security
  slug: vela-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vela-labs
tags:
- Company
- E-Commerce
- Sellers
- Listings
- Bulk Editing
- Etsy
- Shopify
- eBay
- Artificial Intelligence
website: https://welcome.getvela.com
---
