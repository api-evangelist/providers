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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/findyjapan/llms/findyjapan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findyjapan-llms.txt
- group: agent
  href: https://artifacts.apis.io/findyjapan/well-known/findyjapan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findyjapan-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://findy.co.jp/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findy.co.jp/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://findy.co.jp/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Findy
- group: other
  href: https://artifacts.apis.io/findyjapan/hosts/findyjapan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/findyjapan-hosts.yml
- group: other
  href: https://artifacts.apis.io/findyjapan/vendors/findyjapan-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/findyjapan-vendors.yml
- group: auth
  href: https://artifacts.apis.io/findyjapan/security/findyjapan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findyjapan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findy.co.jp
coverage:
  detail: No public API documentation or machine-readable contract was found after probing common spec URLs on the provider's hosts.
  evidence:
  - status: 404
    url: https://findy.co.jp/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: 'Findyjapan is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://findy.co.jp/wp-content/themes/findy-corporate/assets/images/common/ogp.png
layout: provider
modified: '2026-12-01'
name: Findyjapan
nav: Providers
network: true
overview: Findyjapan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 20
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 7.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Findyjapan Domain Security
  slug: findyjapan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findyjapan
tags:
- Company
website: https://findy.co.jp
---
