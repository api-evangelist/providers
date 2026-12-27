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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 10.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/wellbeingnutrition/llms/wellbeingnutrition-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellbeingnutrition-llms.txt
- group: agent
  href: https://artifacts.apis.io/wellbeingnutrition/mcp/wellbeingnutrition-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wellbeingnutrition-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wellbeingnutrition/well-known/wellbeingnutrition-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wellbeingnutrition-well-known.yml
- group: other
  href: https://artifacts.apis.io/wellbeingnutrition/hosts/wellbeingnutrition-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wellbeingnutrition-hosts.yml
- group: other
  href: https://artifacts.apis.io/wellbeingnutrition/vendors/wellbeingnutrition-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wellbeingnutrition-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wellbeingnutrition.com/pages/press
- group: auth
  href: https://artifacts.apis.io/wellbeingnutrition/security/wellbeingnutrition-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellbeingnutrition-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellbeingnutrition.com/
- group: company
  title: ''
  type: Blog
  url: https://wellbeingnutrition.com/pages/blogs/
- group: operate
  title: ''
  type: Support
  url: https://wellbeingnutrition.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellbeingnutrition.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellbeingnutrition.com/pages/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/company/wellbeing-nutrition
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/WBN_India
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCaXzqAwiiRCOYLLJt0Iv0jA/featured
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wellbeing.nutrition
- group: other
  title: ''
  type: X-SecondaryMarket
  url: https://equityzen.com/company/wellbeingnutrition
created: '2026-12-25'
description: Wellbeing Nutrition is an Indian health and wellness brand, operated by Nutritionalab Private Limited, that sells organic, whole-food and plant-based nutritional supplements, multivitamins and beauty supplements direct to consumers through its online store at wellbeingnutrition.com. It describes itself as India's first one-stop-shop for organic, whole foods and multivitamin supplements. The company does not publish a public developer API or developer portal; its storefront runs on Shopify.
image: https://wellbeingnutrition.com/cdn/shop/files/og-img-wellbeing.webp?v=1649309642
layout: provider
mcp_servers:
- description: The Shopify-hosted Storefront MCP endpoint served on the wellbeingnutrition.com storefront. It is a platform feature Shopify provides on every store at https://{shop}/api/mcp (documented at https://sh
  name: Wellbeing Nutrition Storefront MCP Server
  slug: wellbeing-nutrition-storefront-mcp-server
modified: '2026-12-25'
name: Wellbeing Nutrition
nav: Providers
network: true
overview: 'Wellbeing Nutrition is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, Dietary Supplements, Health and Wellness, and E-Commerce.


  Wellbeing Nutrition''s developer surface includes engineering blog, support, YouTube channel, and 14 more developer resources.'
plans:
- name: Wellbeing Nutrition Plans Pricing
  plan_count: 0
  slug: wellbeingnutrition-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Wellbeing Nutrition Rate Limits
  slug: wellbeingnutrition-rate-limits
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wellbeing Nutrition Domain Security
  slug: wellbeingnutrition-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wellbeingnutrition
tags:
- Company
- Nutrition
- Dietary Supplements
- Health and Wellness
- E-Commerce
- Consumer Goods
- India
website: https://wellbeingnutrition.com/
---
