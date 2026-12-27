---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/bestasiahotels-com/llms/bestasiahotels-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bestasiahotels-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bestasiahotels-com/hosts/bestasiahotels-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bestasiahotels-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bestasiahotels-com/vendors/bestasiahotels-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bestasiahotels-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bestasiahotels.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://bestasiahotels.com/blog/
- group: auth
  href: https://artifacts.apis.io/bestasiahotels-com/security/bestasiahotels-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestasiahotels-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bestasiahotels.com/
- group: other
  href: https://artifacts.apis.io/bestasiahotels-com/privacy/bestasiahotels-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bestasiahotels-com-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: The site bestasiahotels.com provides hotel booking content and has no developer API.
  evidence:
  - status: 200
    url: https://bestasiahotels.com/
  reason: not-a-software-company
  state: none
created: '2026-11-02'
description: Best Asia Hotels provides hotel guides and travel information across Asian destinations. The site offers curated lists of hotels, comparisons by neighbourhood, trip type, and practical travel needs, helping travelers plan stays in cities such as Singapore, Hong Kong, Tokyo, Bangkok, and more.
image: https://bestasiahotels.com/og-default.svg
layout: provider
modified: '2026-11-02'
name: Best Asia Hotels
nav: Providers
network: true
overview: 'Best Asia Hotels is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Hotels, Asia, Guides, and Tourism.


  Best Asia Hotels'' developer surface includes engineering blog and 7 more developer resources.'
plans:
- name: Best Asia Hotels Plans Pricing
  plan_count: 0
  slug: bestasiahotels-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Best Asia Hotels Rate Limits
  slug: bestasiahotels-com-rate-limits
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
  coverage:
    artifact_dirs: 23
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.9
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Best Asia Hotels Authentication
  slug: bestasiahotels-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Best Asia Hotels Domain Security
  slug: bestasiahotels-com-domain-security
  summary_line: TLSv1.3
slug: bestasiahotels-com
tags:
- Travel
- Hotels
- Asia
- Guides
- Tourism
- Company
website: https://bestasiahotels.com/
---
