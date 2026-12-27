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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/idein/well-known/idein-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/idein-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/idein/well-known/idein-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idein-well-known.yml
- group: build
  href: https://artifacts.apis.io/idein/packages/idein-packages.yml
  title: ''
  type: SDKs
  url: packages/idein-packages.yml
- group: build
  href: https://artifacts.apis.io/idein/packages/idein-packages.yml
  title: ''
  type: Packages
  url: packages/idein-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://idein.jp/ja/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://idein.jp/ja/news/
- group: company
  title: ''
  type: Blog
  url: https://blog.idein.jp/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Idein
- group: other
  href: https://artifacts.apis.io/idein/hosts/idein-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/idein-hosts.yml
- group: other
  href: https://artifacts.apis.io/idein/vendors/idein-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/idein-vendors.yml
- group: auth
  href: https://artifacts.apis.io/idein/security/idein-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idein-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idein.jp
created: '2026-12-03'
description: 'Idein is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://idein.jp/assets/ogp.png
layout: provider
modified: '2026-12-03'
name: Idein
nav: Providers
network: true
overview: 'Idein is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Idein''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.3
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 42.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idein/idein-2026-12-08T215838.png
security:
- kind: domain-security
  name: Idein Domain Security
  slug: idein-domain-security
  summary_line: TLSv1.3 · DMARC
slug: idein
tags:
- Company
website: https://idein.jp
---
