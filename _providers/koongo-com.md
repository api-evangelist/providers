---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Koongo provides integration APIs for marketplace connections, documented in their help center.
  name: Koongo API
  slug: api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/koongo-com/well-known/koongo-com-koongo-atlassian-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koongo-com-koongo-atlassian-net-security.txt
- group: commercial
  href: https://artifacts.apis.io/koongo-com/plans/koongo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koongo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/koongo-com/llms/koongo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koongo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/koongo-com/well-known/koongo-com-koongo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koongo-com-koongo-security.txt
- group: auth
  href: https://artifacts.apis.io/koongo-com/well-known/koongo-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koongo-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/koongo-com/well-known/koongo-com-api-atlassian-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koongo-com-api-atlassian-net-security.txt
- group: agent
  href: https://artifacts.apis.io/koongo-com/well-known/koongo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koongo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/koongo-com/hosts/koongo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koongo-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.koongo.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resources.koongo.com/documents/Privacy-Policy.pdf
- group: commercial
  title: ''
  type: Pricing
  url: https://www.koongo.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://my.koongo.com/customer/account/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koongo-com
- group: company
  title: ''
  type: Blog
  url: https://www.koongo.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.koongo.com/en/articles/8582799-custom-channel-layout-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.koongo.com/
- group: auth
  href: https://artifacts.apis.io/koongo-com/security/koongo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koongo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koongo.com/
coverage:
  checked: '2026-11-14'
  detail: Documentation provides integration guides but no public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://api.koongo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Automate multichannel selling with Koongo. Connect your e‑commerce store to over 500 marketplaces and marketing channels, synchronize products, inventory, pricing, and orders, and grow your business from one platform. Free plan available.
layout: provider
modified: '2026-11-13'
name: Koongo
nav: Providers
network: true
overview: 'Koongo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Automation, Integration, and Multi-Channel.


  Koongo''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
plans:
- name: Koongo Plans Pricing
  plan_count: 1
  slug: koongo-com-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koongo-com/koongo-com-2026-12-08T223340.png
security:
- kind: domain-security
  name: Koongo Domain Security
  slug: koongo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: koongo-com
tags:
- E-Commerce
- Marketplace
- Automation
- Integration
- Multi-Channel
website: https://koongo.com/
---
