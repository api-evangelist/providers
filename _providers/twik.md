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
- group: commercial
  href: https://artifacts.apis.io/twik/plans/twik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twik-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/twik/hosts/twik-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/twik-hosts.yml
- group: auth
  href: https://artifacts.apis.io/twik/security/twik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.twik.io/
- group: company
  title: ''
  type: Blog
  url: https://www.twik.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.twik.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.twik.io/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twik.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twik.io/privacy/
coverage:
  checked: '2026-12-25'
  detail: Twik's website and sitemap name only marketing and legal pages (Blog, Pricing, Privacy, Terms); no developer portal, API reference, SDK or machine-readable spec is published, and no public documentation page links to one. api.twik.io serves only a status probe and panel.twik.io is the gated admin console.
  evidence:
  - status: 404
    url: https://www.twik.io/developers/
  - status: 404
    url: https://www.twik.io/docs/
  - status: 404
    url: https://www.twik.io/api/
  - status: 200
    url: https://api.twik.io/
  - status: 200
    url: https://www.twik.io/page-sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Twik is a cookieless AI-powered web analytics and autonomous optimization platform for Shopify, Wix, and other e-commerce sites. Operated by Twik Technologies LTD and headquartered in Tel Aviv, it recovers lost marketing signals, re-identifies anonymous visitors with a lifetime ID, maps user funnels, and personalizes product catalogs, navigation, search results, and recommendations to lift conversion rates without changes to site code.
image: https://www.twik.io/wp-content/uploads/2022/03/twik-Logo.svg
layout: provider
modified: '2026-12-25'
name: Twik
nav: Providers
network: true
overview: 'Twik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Analytics, Personalization, and E-Commerce.


  Twik''s developer surface includes engineering blog, pricing, support, and 6 more developer resources.'
plans:
- name: Twik Plans Pricing
  plan_count: 6
  slug: twik-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Twik Domain Security
  slug: twik-domain-security
  summary_line: TLSv1.3 · DMARC
slug: twik
tags:
- Company
- Artificial Intelligence
- Analytics
- Personalization
- E-Commerce
- Shopify
- Wix
- Conversion Optimization
- Marketing Attribution
- Web Optimization
website: https://www.twik.io/
---
