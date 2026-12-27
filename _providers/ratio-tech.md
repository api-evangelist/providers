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
  href: https://artifacts.apis.io/ratio-tech/hosts/ratio-tech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ratio-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/ratio-tech/vendors/ratio-tech-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ratio-tech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ratio.co.uk/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ratio.co.uk/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rationetwork
- group: auth
  href: https://artifacts.apis.io/ratio-tech/security/ratio-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ratio-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ratio.co.uk
coverage:
  checked: '2026-12-24'
  detail: No public API contract discovered; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://ratio.co.uk/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: 'Ratio Tech is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-20'
name: Ratio
nav: Providers
network: true
overview: Ratio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Software, Product, Commercial partners, and Startups.
random_paper: 8
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ratio Domain Security
  slug: ratio-tech-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ratio-tech
tags:
- Fintech
- Software
- Product
- Commercial partners
- Startups
- Investor
website: https://ratio.co.uk
---
