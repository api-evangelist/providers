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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Justicetea services, discovered via the provider's GraphQL endpoint.
  name: Justicetea API
  slug: justicetea-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/justicetea/llms/justicetea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justicetea-llms.txt
- group: agent
  href: https://artifacts.apis.io/justicetea/well-known/justicetea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justicetea-well-known.yml
- group: other
  href: https://artifacts.apis.io/justicetea/hosts/justicetea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justicetea-hosts.yml
- group: other
  href: https://artifacts.apis.io/justicetea/vendors/justicetea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justicetea-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://justicetea.com/pages/press
- group: auth
  href: https://artifacts.apis.io/justicetea/security/justicetea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justicetea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justicetea.com
- group: company
  title: ''
  type: Blog
  url: https://justicetea.com/blogs/news
- group: company
  title: ''
  type: About
  url: https://justicetea.com/pages/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://justicetea.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://justicetea.com/policies/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://justicetea.com/pages/contact
coverage:
  checked: '2026-12-05'
  detail: GraphQL endpoint exists but no machine‑readable contract could be retrieved without authentication or POST.
  evidence:
  - status: 200
    url: https://justicetea.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Justicetea, operating as Just Ice Tea, is a consumer brand offering organic brewed iced teas and cold brew beverages. Their mission is to provide better choices with real tea leaves, real fruit juice, and minimal sweeteners, emphasizing sustainability and community impact. The company shares its story, impact initiatives, and product lineup through its website and blog, engaging customers via social media and a storefront.
image: http://justicetea.com/cdn/shop/files/website_banner.png?v=1775246045
layout: provider
modified: '2026-12-04'
name: Justicetea
nav: Providers
network: true
overview: 'Justicetea is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Organic, Tea, and Sustainability.


  Justicetea''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justicetea/justicetea-2026-12-08T222229.png
security:
- kind: domain-security
  name: Justicetea Domain Security
  slug: justicetea-domain-security
  summary_line: TLSv1.3 · HSTS
slug: justicetea
tags:
- Company
- Beverages
- Organic
- Tea
- Sustainability
website: https://justicetea.com
---
