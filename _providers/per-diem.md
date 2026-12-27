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
  href: https://artifacts.apis.io/per-diem/plans/per-diem-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/per-diem-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/per-diem/changelog/per-diem-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/per-diem-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tryperdiem.com/
- group: design
  href: https://artifacts.apis.io/per-diem/lifecycle/per-diem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/per-diem-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/per-diem/llms/per-diem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/per-diem-llms.txt
- group: other
  href: https://artifacts.apis.io/per-diem/hosts/per-diem-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/per-diem-hosts.yml
- group: build
  href: https://artifacts.apis.io/per-diem/integrations/per-diem-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/per-diem-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/per-diem/vendors/per-diem-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/per-diem-vendors.yml
- group: auth
  href: https://artifacts.apis.io/per-diem/security/per-diem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/per-diem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryperdiem.com
- group: company
  title: ''
  type: Blog
  url: https://tryperdiem.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://tryperdiem.com/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tryperdiem.com/get-started
- group: start
  title: ''
  type: Login
  url: https://dashboard.tryperdiem.com/signin
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.tryperdiem.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://tryperdiem.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryperdiem.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryperdiem.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://tryperdiem.com/help-center
- group: company
  title: ''
  type: Newsroom
  url: https://tryperdiem.com/newsroom
coverage:
  checked: '2026-12-23'
  detail: Per Diem sells branded ordering apps and loyalty for Square merchants as an end-user product; its site, llms.txt index of 373 pages and help center document no developer API, and api.tryperdiem.com is a private app backend whose root returns only {"code":"ok","version":"0.1.1"} with no published contract.
  evidence:
  - status: 200
    url: https://tryperdiem.com/llms.txt
  - status: 200
    url: https://api.tryperdiem.com/
  - status: 404
    url: https://www.tryperdiem.com/integrations
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Per Diem offers branded mobile apps, websites, loyalty programs, and marketing tools that integrate directly with Square POS for coffee shops, restaurants, bakeries, smoothie shops, and franchise locations. The platform enables customers to order ahead, pay with Apple Pay or store credit, and earn rewards without requiring third‑party delivery services. It provides merchants with a custom app, menu management, push notifications, and email/SMS marketing, all synced to their existing Square setup.
image: https://www.tryperdiem.com/og-default.png
layout: provider
modified: '2026-12-23'
name: Per Diem
nav: Providers
network: true
overview: 'Per Diem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile App, Online Ordering, Loyalty, Marketing, and Café Solutions.


  Per Diem''s developer surface includes changelog, engineering blog, getting-started guide, signup flow, pricing, support, and 14 more developer resources.'
plans:
- name: Per Diem Plans Pricing
  plan_count: 3
  slug: per-diem-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 28.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Per Diem Domain Security
  slug: per-diem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: per-diem
tags:
- Mobile App
- Online Ordering
- Loyalty
- Marketing
- Café Solutions
- Square
- Restaurant
website: https://tryperdiem.com
---
