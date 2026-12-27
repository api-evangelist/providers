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
  href: https://artifacts.apis.io/grifin/plans/grifin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grifin-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/grifin/llms/grifin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grifin-llms.txt
- group: other
  href: https://artifacts.apis.io/grifin/hosts/grifin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grifin-hosts.yml
- group: other
  href: https://artifacts.apis.io/grifin/vendors/grifin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grifin-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.grifin.com/knowledge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grifin.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.grifin.com/blog
- group: auth
  href: https://artifacts.apis.io/grifin/security/grifin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grifin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grifin.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://help.grifin.com/mcp
  - status: 200
    url: https://www.grifin.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Grifin is a fintech platform that lets users automatically invest in the companies whose products they purchase. By linking shopping accounts, Grifin rounds up purchases and invests the spare change into fractional shares of brands, enabling everyday consumers to build a diversified portfolio. The service offers a mobile app, a web dashboard, and educational resources on adaptive investing, aiming to make investing simple, transparent, and aligned with personal spending habits. Grifin emphasizes security, regulatory compliance, and fee transparency, providing users with tools to track their investments and understand the impact of their spending decisions.
image: https://uploads-ssl.webflow.com/5f57e132e59ac3317b589770/5f807b1208444f3852c5f3e6_GrifinLogo%20with%20RaindropLogo%20(registered).png
layout: provider
modified: '2026-12-02'
name: Grifin
nav: Providers
network: true
overview: 'Grifin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Investing, Shopping, Fractional Shares, and Consumer Finance.


  Grifin''s developer surface includes support, engineering blog, and 7 more developer resources.'
plans:
- name: Grifin Plans Pricing
  plan_count: 2
  slug: grifin-plans-pricing
random_paper: 39
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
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
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grifin/grifin-2026-12-08T213324.png
security:
- kind: domain-security
  name: Grifin Domain Security
  slug: grifin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: grifin
tags:
- Fintech
- Investing
- Shopping
- Fractional Shares
- Consumer Finance
website: https://www.grifin.com/
---
