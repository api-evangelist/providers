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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/typology/llms/typology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typology-llms.txt
- group: other
  href: https://artifacts.apis.io/typology/hosts/typology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/typology-hosts.yml
- group: other
  href: https://artifacts.apis.io/typology/vendors/typology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/typology-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.typology.com/account/login
- group: auth
  href: https://artifacts.apis.io/typology/security/typology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.typology.com/
- group: operate
  title: ''
  type: Support
  url: https://www.typology.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.typology.com/carnet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.typology.com/conditions-generales-de-vente
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.typology.com/politique-de-confidentialite
- group: company
  title: ''
  type: Careers
  url: https://www.typology.com/rejoindre-lequipe
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/typologyparis/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@typologyparis
coverage:
  checked: '2026-12-24'
  detail: Typology is a DTC skincare storefront whose site publishes no developer docs or API pages (/developers and /api return 404, its llms.txt is a product catalog), no contract was found on www.typology.com or api.typology.com, and the only API-shaped host is a private storefront GraphQL backend (appsync-fr.typology.com) that is undocumented and was not called.
  evidence:
  - status: 404
    url: https://www.typology.com/developers
  - status: 404
    url: https://www.typology.com/api
  - status: 200
    url: https://www.typology.com/llms.txt
  - status: 403
    url: https://www.typology.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Typology is a Paris-based skincare and personal-care brand that designs and manufactures natural, vegan products in France, sold direct-to-consumer through its own websites (France, UK, US, Germany, Italy, Netherlands, Japan and global storefronts) along with an online skin diagnostic. The company is B Corp certified and has a secondary-market listing on Nasdaq Private Market. It publishes no public developer API or documentation; its storefronts load a private GraphQL backend (appsync-fr.typology.com) that we observed but did not call.
image: https://www.typology.com/touchicon.png
layout: provider
modified: '2026-12-24'
name: Typology
nav: Providers
network: true
overview: 'Typology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Cosmetics, Consumer Goods, and E-Commerce.


  Typology''s developer surface includes support, engineering blog, and 11 more developer resources.'
plans:
- name: Typology Plans Pricing
  plan_count: 0
  slug: typology-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Typology Rate Limits
  slug: typology-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Typology Domain Security
  slug: typology-domain-security
  summary_line: TLSv1.3 · DMARC
slug: typology
tags:
- Company
- Skincare
- Cosmetics
- Consumer Goods
- E-Commerce
- Direct to Consumer
- Beauty
- France
website: https://www.typology.com/
---
