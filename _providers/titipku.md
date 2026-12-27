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
- group: other
  href: https://artifacts.apis.io/titipku/hosts/titipku-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/titipku-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://titipku.com
- group: auth
  href: https://artifacts.apis.io/titipku/security/titipku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/titipku-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://titipku.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://titipku.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://titipku.com/privasi
- group: company
  title: ''
  type: Newsroom
  url: https://titipku.com/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/titipku/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://titipku.com/faq
coverage:
  checked: '2026-12-24'
  detail: Titipku (PT Terang Bagi Bangsa) is a consumer grocery app whose site links only to its app-store listings, FAQ and legal pages; /developers and /api return 404, api.titipku.com does not resolve, and the linked blog.titipku.com redirects to an invalid host.
  evidence:
  - status: 200
    url: https://titipku.com
  - status: 404
    url: https://titipku.com/developers
  - status: 404
    url: https://titipku.com/api
  - status: 404
    url: https://titipku.com/llms.txt
  - status: 200
    url: https://titipku.com/sitemap-0.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Titipku is an Indonesian online grocery marketplace operated by PT Terang Bagi Bangsa (BSD, Tangerang) that lets shoppers buy vegetables, fruit, meat and daily staples from traditional markets and supermarkets near them through its iOS and Android apps. Orders from many market stalls (lapak) are combined in one checkout and bought and delivered by trained Jatiper personal shoppers, and a Titipku B2B channel sells stock to traders, with the stated aim of bringing small market merchants (UMKM) online. Backed by Y Combinator. Titipku publishes no public API or developer program.
image: https://titipku.com/_next/static/images/titipku-og-de731a0024e20fddfc810d9ef88275be.webp
layout: provider
modified: '2026-12-24'
name: Titipku
nav: Providers
network: true
overview: 'Titipku is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, E-Commerce, Marketplace, and Indonesia.


  Titipku''s developer surface includes support and 8 more developer resources.'
plans:
- name: Titipku Plans Pricing
  plan_count: 0
  slug: titipku-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Titipku Rate Limits
  slug: titipku-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Titipku Domain Security
  slug: titipku-domain-security
  summary_line: TLSv1.3
slug: titipku
tags:
- Company
- Grocery
- E-Commerce
- Marketplace
- Indonesia
- Delivery
- Consumer
website: https://titipku.com
---
