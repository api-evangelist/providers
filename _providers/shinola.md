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
  href: https://artifacts.apis.io/shinola/llms/shinola-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shinola-llms.txt
- group: agent
  href: https://artifacts.apis.io/shinola/well-known/shinola-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shinola-well-known.yml
- group: other
  href: https://artifacts.apis.io/shinola/hosts/shinola-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shinola-hosts.yml
- group: other
  href: https://artifacts.apis.io/shinola/vendors/shinola-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shinola-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shinola.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shinola.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.shinola.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/shinola/security/shinola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shinola-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shinola.com
coverage:
  checked: '2026-12-21'
  detail: Shinola is a watch and goods retailer with no public developer API.
  evidence:
  - status: 200
    url: https://www.shinola.com
  reason: not-a-software-company
  state: none
created: '2026-12-21'
description: 'Shinola is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://www.shinola.com/cdn/shop/files/AboutUs-Header-Desktop_59926cc2-826f-4861-8190-cac6b599df3d.png?v=1745916997
layout: provider
modified: '2026-12-21'
name: Shinola
nav: Providers
network: true
overview: Shinola is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Watches, Leather Goods, Jewelry, Home Goods, and Accessories.
random_paper: 30
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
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
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shinola Domain Security
  slug: shinola-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shinola
tags:
- Watches
- Leather Goods
- Jewelry
- Home Goods
- Accessories
- Lifestyle
website: https://www.shinola.com
---
