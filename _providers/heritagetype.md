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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/heritagetype/llms/heritagetype-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heritagetype-llms.txt
- group: agent
  href: https://artifacts.apis.io/heritagetype/well-known/heritagetype-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heritagetype-well-known.yml
- group: other
  href: https://artifacts.apis.io/heritagetype/hosts/heritagetype-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heritagetype-hosts.yml
- group: other
  href: https://artifacts.apis.io/heritagetype/vendors/heritagetype-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heritagetype-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heritagetype.com/pages/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.heritagetype.com/apps/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heritagetype.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.heritagetype.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.heritagetype.com/account/login
- group: auth
  href: https://artifacts.apis.io/heritagetype/security/heritagetype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heritagetype-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heritagetype.com
coverage:
  checked: '2026-12-03'
  detail: Heritagetype is a marketplace selling fonts and does not provide a software API.
  evidence:
  - status: 200
    url: https://www.heritagetype.com
  reason: tenant-only
  state: none
created: '2026-12-03'
description: Heritage Type Co. provides a curated marketplace of vintage, modern, and decorative fonts and illustrations for designers and creators. Their online store offers collections spanning serif, sans‑serif, script, display, and art‑deco styles, along with free resources, tutorials, and a blog. The company emphasizes high‑quality typefaces and design assets, supporting customers through detailed product pages, terms of service, privacy policy, and a help center.
image: https://cdn.shopify.com/s/files/1/0325/8312/3075/files/Heritage_Type_Co_Share_c4293adb-251d-4d4f-83fc-474c8f8a3583.jpg?v=1631609845
layout: provider
modified: '2026-12-03'
name: Heritagetype
nav: Providers
network: true
overview: 'Heritagetype is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fonts, Design, Marketplace, and Typography.


  Heritagetype''s developer surface includes support and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heritagetype/heritagetype-2026-12-08T214437.png
security:
- kind: domain-security
  name: Heritagetype Domain Security
  slug: heritagetype-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heritagetype
tags:
- Company
- Fonts
- Design
- Marketplace
- Typography
website: https://www.heritagetype.com
---
