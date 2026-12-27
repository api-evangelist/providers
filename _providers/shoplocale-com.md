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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 12.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Universal Commerce Protocol (UCP 2026-08-25) MCP endpoint on the Locale Shopify storefront, advertised in agents.md and /.well-known/ucp, offering catalog search and lookup, product details, cart and '
  name: Locale UCP MCP Server
  slug: ucp-mcp
- description: Shopify storefront MCP endpoint on the Locale store that answers natural-language questions about store policies (refund, shipping, privacy, subscription, contact) and FAQs.
  name: Locale Storefront MCP Server
  slug: storefront-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/shoplocale-com/plans/shoplocale-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shoplocale-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shoplocale-com/conventions/shoplocale-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shoplocale-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/shoplocale-com/conventions/shoplocale-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shoplocale-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/shoplocale-com/llms/shoplocale-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shoplocale-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shoplocale-com/well-known/shoplocale-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shoplocale-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shoplocale-com/hosts/shoplocale-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shoplocale-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/shoplocale-com/integrations/shoplocale-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shoplocale-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shoplocale-com/vendors/shoplocale-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shoplocale-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shoplocale-com/security/shoplocale-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shoplocale-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shoplocale.com
- group: company
  title: ''
  type: Blog
  url: https://www.shoplocale.com/pages/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shoplocale.com/pages/select-plan
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shoplocale.com/pages/select-plan
- group: start
  title: ''
  type: Login
  url: https://www.shoplocale.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shoplocale.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shoplocale.com/pages/terms-of-service
- group: docs
  title: ''
  type: Documentation
  url: https://www.shoplocale.com/agents.md
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.shoplocale.com/pages/dns
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.shoplocale.com/pages/dns
created: '2026-12-23'
description: 'Locale is a Y Combinator-backed prepared-meal subscription service delivering high-protein meals weekly in the San Francisco Bay Area and Los Angeles, built without seed oils or refined sugar, packed in reusable glass jars, and backed by published third-party lab testing. Its Shopify storefront exposes agent commerce surfaces: a Universal Commerce Protocol (UCP) MCP server for catalog search, carts and checkout, a Storefront MCP server answering policy and FAQ questions, plus llms.txt and agents.md guidance.'
image: http://www.shoplocale.com/cdn/shop/files/meta_image.png?v=1743788892
layout: provider
mcp_servers:
- description: Remote MCP server at www.shoplocale.com; 15 tools listed.
  name: Locale MCP Server
  slug: shoplocale-com-mcp-yml
modified: '2026-12-23'
name: Locale
nav: Providers
network: true
overview: 'Locale is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Meal Delivery, High-Protein, Health Food, Subscription, and E-Commerce.


  Locale''s developer surface includes engineering blog, getting-started guide, pricing, documentation, and 15 more developer resources.'
plans:
- name: Locale Plans Pricing
  plan_count: 1
  slug: shoplocale-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Locale Rate Limits
  slug: shoplocale-com-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 22.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Locale Domain Security
  slug: shoplocale-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shoplocale-com
tags:
- Meal Delivery
- High-Protein
- Health Food
- Subscription
- E-Commerce
- Agentic Commerce
- MCP
website: https://www.shoplocale.com
---
