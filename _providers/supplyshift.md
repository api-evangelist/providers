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
- group: agent
  href: https://artifacts.apis.io/supplyshift/llms/supplyshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supplyshift-llms.txt
- group: other
  href: https://artifacts.apis.io/supplyshift/hosts/supplyshift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/supplyshift-hosts.yml
- group: other
  href: https://artifacts.apis.io/supplyshift/vendors/supplyshift-vendors.yml
  title: ''
  type: Vendors
  url: vendors/supplyshift-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sphera.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sphera.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://sphera.com/company/news/
- group: other
  title: ''
  type: Leadership
  url: https://sphera.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://sphera.com/resources/blog/psa-for-csrd-and-portfolio-strategy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SupplyShift
- group: auth
  href: https://artifacts.apis.io/supplyshift/security/supplyshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supplyshift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.supplyshift.net/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://app.supplyshift.net/mcp
  - status: 200
    url: http://www.supplyshift.net/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Sphera, the brand that includes the former SupplyShift, provides a Supplier Engagement solution that enables organizations to automate outreach, collect and validate supplier information, and integrate the data into risk and sustainability platforms. The software is aimed at buyers and supply chain teams seeking to improve visibility, compliance and risk scoring across their supplier base.
image: https://sphera.com/wp-content/uploads/2025/06/alexandre-debieve-FO7JIlwjOtU-unsplash-scaled.jpg
layout: provider
modified: '2026-10-24'
name: SupplyShift
nav: Providers
network: true
overview: 'SupplyShift is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Supplier Engagement, Supply Chain Risk Management, Sustainability, Compliance, and Procurement.


  SupplyShift''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supplyshift/supplyshift-2026-11-03T144052.png
security:
- kind: domain-security
  name: SupplyShift Domain Security
  slug: supplyshift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supplyshift
tags:
- Supplier Engagement
- Supply Chain Risk Management
- Sustainability
- Compliance
- Procurement
- Risk Management
- Software
website: http://www.supplyshift.net/
---
