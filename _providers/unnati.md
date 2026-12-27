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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/unnati/hosts/unnati-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unnati-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://unnati.ag/category/news/
- group: auth
  href: https://artifacts.apis.io/unnati/security/unnati-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unnati-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unnati.ag/
- group: company
  title: ''
  type: About
  url: https://unnati.ag/about-unnati/
- group: operate
  title: ''
  type: Support
  url: https://unnati.ag/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://unnati.ag/category/blogs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unnati.ag/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unnatiagri/
- group: other
  title: ''
  type: X
  url: https://x.com/unnatiagri
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@unnatiagri/featured
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/unnati
coverage:
  checked: '2026-12-24'
  detail: unnati.ag is a WordPress marketing site whose page sitemap lists 12 pages (home, about, products, capabilities-services, Unnati Choupal, Trucide, impact report, contact, policies) with no developer, API or docs page; the only JSON surface is the stock WordPress /wp-json/ CMS endpoint, api.unnati.ag does not resolve, and the preflight saw /mcp return 403 to a control path as well. Identity note - real domain unnatiagri.com -> unnati.ag (Akshamaala Solutions Pvt. Ltd.); www.unnati.org is an unrelated non-profit.
  evidence:
  - status: 200
    url: https://unnati.ag/page-sitemap.xml
  - status: 200
    url: https://unnati.ag/capabilities-services/
  - status: 200
    url: https://unnati.ag/wp-json/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Unnati (Unnati Agritech, operated by Akshamaala Solutions Pvt. Ltd.) is an Indian agri-fintech and agri-input distribution company founded in 2017. Its tech-enabled platform connects agri-input brands and manufacturers, retailers, agronomists, financiers and small and medium landholding farmers, combining digital distribution of seeds, crop nutrition and crop protection products with AI-powered agronomy advisory (Krisharthi) and embedded financing. No public developer API or developer portal was found on its website.
image: https://unnati.ag/wp-content/uploads/2025/12/color-logo.webp
layout: provider
modified: '2026-12-24'
name: Unnati
nav: Providers
network: true
overview: 'Unnati is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Fintech, and India.


  Unnati''s developer surface includes support, engineering blog, YouTube channel, and 9 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unnati Domain Security
  slug: unnati-domain-security
  summary_line: TLSv1.3 · HSTS
slug: unnati
tags:
- Company
- Agriculture
- AgTech
- Fintech
- India
- Supply Chain
- Farmers
website: https://unnati.ag/
---
