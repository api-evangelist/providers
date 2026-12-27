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
- description: GraphQL endpoint providing access to Laifen product data.
  name: Laifen GraphQL API
  slug: laifen-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/laifen/llms/laifen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laifen-llms.txt
- group: agent
  href: https://artifacts.apis.io/laifen/well-known/laifen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laifen-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.laifentech.com/pages/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.laifentech.com/pages/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.laifentech.com/pages/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.laifentech.com/pages/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laifentech
- group: other
  href: https://artifacts.apis.io/laifen/hosts/laifen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/laifen-hosts.yml
- group: other
  href: https://artifacts.apis.io/laifen/vendors/laifen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/laifen-vendors.yml
- group: auth
  href: https://artifacts.apis.io/laifen/security/laifen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laifen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.laifentech.com
coverage:
  checked: '2026-12-05'
  detail: The Laifen website is a product e‑commerce site rendered with JavaScript and provides no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.laifen.net
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Laifen is a consumer electronics brand offering high‑speed hair dryers, electric toothbrushes, shavers and related accessories through its e‑commerce storefront. The website showcases product lines such as Swift, Air, Wave Lite and various accessories, emphasizing fast performance and modern design. While the company provides detailed product information, pricing, and purchase options, it does not expose public machine‑readable API specifications. The site is rendered with JavaScript and serves primarily as a retail portal rather than a developer platform.
image: https://www.laifentech.com/cdn/shop/files/laifen-official-logo.png?v=1764055441&width=600
layout: provider
modified: '2026-12-05'
name: Laifen
nav: Providers
network: true
overview: 'Laifen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, E-Commerce, Hair Dryers, and Electric Toothbrushes.


  Laifen''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laifen/laifen-2026-12-08T223846.png
security:
- kind: domain-security
  name: Laifen Domain Security
  slug: laifen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laifen
tags:
- Company
- Consumer Electronics
- E-Commerce
- Hair Dryers
- Electric Toothbrushes
website: https://www.laifentech.com
---
