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
api_count: 1
apis:
- description: The Copia website says businesses configure their inventory and logistics preferences and then "connect through the Copia App or API", and lists API integration customization as a capability. Copia pu
  name: Copia API
  slug: copia-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/gocopia-com/plans/gocopia-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gocopia-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gocopia-com/hosts/gocopia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gocopia-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gocopia.com:443/news/
- group: auth
  href: https://artifacts.apis.io/gocopia-com/security/gocopia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gocopia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gocopia.com/
- group: company
  title: ''
  type: About
  url: https://www.gocopia.com/about-us/
- group: operate
  title: ''
  type: Support
  url: https://www.gocopia.com/faq-support/
- group: company
  title: ''
  type: Blog
  url: https://www.gocopia.com/news/
- group: start
  title: ''
  type: Login
  url: https://portal.gocopia.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gocopia.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gocopia.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gocopia
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gocopia
coverage:
  checked: '2026-12-16'
  detail: gocopia.com says businesses connect "through the Copia App or API", but its 43-page sitemap has no developer or API page, there is no docs host or llms.txt, and the only machine surface is the customer portal (portal.gocopia.com, a React app whose bundle names v2.api.gocopia.com and customer.production.api.gocopia.com, both 404 at root), so API documentation appears to be available only to onboarded customers.
  evidence:
  - status: 404
    url: https://www.gocopia.com/llms.txt
  - status: 200
    url: https://gocopia.com/sitemap-pages.xml
  - status: 200
    url: https://www.gocopia.com/platform/
  - status: 404
    url: https://v2.api.gocopia.com/
  - status: 404
    url: https://customer.production.api.gocopia.com/
  - status: 200
    url: https://www.gocopia.com/
  - status: 200
    url: https://www.gocopia.com/about-us/
  - status: 200
    url: https://www.gocopia.com/faq-support/
  - status: 200
    url: https://www.gocopia.com/news/
  - status: 200
    url: https://www.gocopia.com/legal/
  - status: 200
    url: https://www.gocopia.com/privacy-policy/
  - status: 200
    url: https://portal.gocopia.com/
  reason: customer-only-docs
  state: gated
created: '2026-12-16'
description: Copia (gocopia.com) is a Y Combinator-backed surplus redistribution platform that helps businesses turn excess food and goods into a scalable disposition channel. It matches surplus with nonprofit demand in real time, coordinates flexible pickup and delivery logistics, and produces audit-ready donation records and enterprise reporting, including documentation that can support enhanced federal tax deductions for eligible food donations under the PATH Act. Businesses and nonprofits connect through the Copia App, the web Portal, and an API that the company mentions on its website.
image: https://cms.copia.aftershock.agency/wp-content/uploads/2024/01/Press-Release-Photo-1.png
layout: provider
modified: '2026-12-16'
name: Copia
nav: Providers
network: true
overview: 'Copia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Waste, Surplus Redistribution, Donations, and Non-Profit.


  Copia''s developer surface includes support, engineering blog, and 11 more developer resources.'
plans:
- name: Copia Plans Pricing
  plan_count: 3
  slug: gocopia-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Copia Rate Limits
  slug: gocopia-com-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Copia Domain Security
  slug: gocopia-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: gocopia-com
tags:
- Company
- Food Waste
- Surplus Redistribution
- Donations
- Non-Profit
- Logistics
- Sustainability
- Reporting
website: https://www.gocopia.com/
---
