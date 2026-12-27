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
    consent_identity: signal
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/international-accelerator/llms/international-accelerator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/international-accelerator-llms.txt
- group: agent
  href: https://artifacts.apis.io/international-accelerator/well-known/international-accelerator-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/international-accelerator-well-known.yml
- group: other
  href: https://artifacts.apis.io/international-accelerator/hosts/international-accelerator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/international-accelerator-hosts.yml
- group: other
  href: https://artifacts.apis.io/international-accelerator/vendors/international-accelerator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/international-accelerator-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.internationalaccelerator.com/news
- group: auth
  href: https://artifacts.apis.io/international-accelerator/security/international-accelerator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/international-accelerator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.internationalaccelerator.com/
coverage:
  checked: '2026-12-04'
  detail: The provider's website contains no API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://www.internationalaccelerator.com/
  reason: not-a-software-company
  state: none
created: '2026-12-04'
description: International Accelerator runs a six‑month program that helps foreign‑born startup founders establish and grow their companies in the United States. The program provides free housing and office space, immigration assistance, mentorship, legal and financial services, and support for fundraising, targeting entrepreneurs seeking to launch and scale in the U.S. market.
image: https://static.wixstatic.com/media/a410d3_51e45ab940c141c6adc09ae2f81e0458~mv2.png/v1/fill/w_1280,h_720,al_c/a410d3_51e45ab940c141c6adc09ae2f81e0458~mv2.png
layout: provider
modified: '2026-12-04'
name: International Accelerator
nav: Providers
network: true
overview: International Accelerator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accelerator, Startups, Immigration Support, Mentorship, and Funding.
random_paper: 2
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/international-accelerator/international-accelerator-2026-12-08T220946.png
security:
- kind: domain-security
  name: International Accelerator Domain Security
  slug: international-accelerator-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: international-accelerator
tags:
- Accelerator
- Startups
- Immigration Support
- Mentorship
- Funding
- Housing
- Legal Services
- Financial Guidance
website: https://www.internationalaccelerator.com/
---
