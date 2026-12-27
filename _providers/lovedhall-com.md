---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/lovedhall-com/plans/lovedhall-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lovedhall-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lovedhall-com/llms/lovedhall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lovedhall-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lovedhall-com/hosts/lovedhall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lovedhall-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lovedhall-com/vendors/lovedhall-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lovedhall-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://lovedhall.com/trust
- group: start
  title: ''
  type: Login
  url: https://lovedhall.com/sign-in
- group: auth
  href: https://artifacts.apis.io/lovedhall-com/security/lovedhall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovedhall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lovedhall.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lovedhall.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://lovedhall.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lovedhall.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lovedhall.com/legal/privacy
created: '2026-11-17'
description: Loved Hall provides an online platform for creating free memorial pages, fundraising, and sharing stories of loved ones. It offers tools for families to organize funeral details, publish obituaries, collect memories, and raise money for services. The service includes customizable booklets, guestbooks, and support resources for grieving families, aiming to simplify the memorial process and preserve legacies.
image: https://lovedhall.com/og/page/home
layout: provider
modified: '2026-11-17'
name: Loved Hall
nav: Providers
network: true
overview: 'Loved Hall is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Memorial, Funeral, Fundraising, and Online Platform.


  Loved Hall''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: Loved Hall Plans Pricing
  plan_count: 3
  slug: lovedhall-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lovedhall-com/lovedhall-com-2026-12-08T225415.png
security:
- kind: domain-security
  name: Loved Hall Domain Security
  slug: lovedhall-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lovedhall-com
tags:
- Company
- Memorial
- Funeral
- Fundraising
- Online Platform
website: https://lovedhall.com/
---
