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
  href: https://artifacts.apis.io/wholesurplus-com/hosts/wholesurplus-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wholesurplus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wholesurplus-com/vendors/wholesurplus-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wholesurplus-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wholesurplus-com/security/wholesurplus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wholesurplus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wholesurplus.com/
- group: company
  title: ''
  type: Blog
  url: https://fazla.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fazla.com/fazla-gizlilik-politikasi/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fazla.com/fazla-membership-and-terms-of-use-agreement/
- group: operate
  title: ''
  type: Support
  url: https://fazla.com/en/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.fazla.com/tr/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fazlagida/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fazla.com/ilgili-kisi-basvuru-formu/
coverage:
  checked: '2026-12-24'
  detail: wholesurplus.com 301-redirects to fazla.com, a WordPress marketing site for Fazla waste-management services whose only product surface is the login-walled app.fazla.com; no docs, developer portal, OpenAPI, GraphQL, MCP or llms.txt is published, and api.fazla.com / api.wholesurplus.com do not resolve.
  evidence:
  - status: 301
    url: https://wholesurplus.com/
  - status: 200
    url: https://fazla.com/en/
  - status: 200
    url: https://app.fazla.com/
  - status: 404
    url: https://fazla.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Whole Surplus (wholesurplus.com) is the digital surplus management platform of Fazla, the Istanbul-based waste-management and circular-economy company operated by Fazla Gıda Anonim Şirketi and backed by Techstars. wholesurplus.com now redirects to fazla.com, where Fazla offers Fazla Market (a marketplace for near-expiry and surplus products), donation and animal-feed routing, recycling, a Smart Scale System for measuring food waste, and sustainability consultancy for manufacturers, retailers, HoReCa and municipalities. No public developer API is published.
image: https://fazla.com/wp-content/uploads/2022/12/fazla-default-sm-image.jpg
layout: provider
modified: '2026-12-24'
name: Whole Surplus
nav: Providers
network: true
overview: 'Whole Surplus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Waste Management, Circular Economy, Food Waste, and Sustainability.


  Whole Surplus'' developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Whole Surplus Plans Pricing
  plan_count: 0
  slug: wholesurplus-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Whole Surplus Rate Limits
  slug: wholesurplus-com-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 8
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
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Whole Surplus Domain Security
  slug: wholesurplus-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wholesurplus-com
tags:
- Company
- Waste Management
- Circular Economy
- Food Waste
- Sustainability
- Marketplace
- Turkey
website: https://wholesurplus.com/
---
