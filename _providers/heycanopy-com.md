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
- group: other
  href: https://artifacts.apis.io/heycanopy-com/hosts/heycanopy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heycanopy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heycanopy-com/vendors/heycanopy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heycanopy-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heycanopy.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.heycanopy.com/en_US/account-setup/can-i-invest-on-canopy-as-a-non-us-investor
- group: docs
  title: ''
  type: Documentation
  url: https://help.heycanopy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HeyCanopy
- group: auth
  href: https://artifacts.apis.io/heycanopy-com/security/heycanopy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heycanopy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heycanopy.com
- group: other
  href: https://artifacts.apis.io/heycanopy-com/privacy/heycanopy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heycanopy-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.heycanopy.com/mcp
  - status: 200
    url: https://heycanopy.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Canopy provides investment fund infrastructure solutions, offering tools and services for fund managers to streamline operations, reporting, and compliance. The platform focuses on modernizing the financial services workflow with APIs that enable data integration, portfolio management, and investor communications. It aims to serve both emerging and established funds, enhancing efficiency and transparency across the investment lifecycle.
image: https://cdn.prod.website-files.com/61c1c0b4e368108c5ab02f30/62385d67c46d9a32873c39aa_canopy_dark.png
layout: provider
modified: '2026-10-25'
name: Canopy
nav: Providers
network: true
overview: 'Canopy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Investment Fund Infrastructure, Private Equity, Fundraising Software, and Capital Deployment.


  Canopy''s developer surface includes getting-started guide, documentation, and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/heycanopy-com/heycanopy-com-2026-11-03T133352.png
security:
- kind: domain-security
  name: Canopy Domain Security
  slug: heycanopy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: heycanopy-com
tags:
- Investment Fund Infrastructure
- Private Equity
- Fundraising Software
- Capital Deployment
website: https://heycanopy.com
---
