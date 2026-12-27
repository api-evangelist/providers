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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rewardsweb provides a platform for loyalty programs and merchant integration, documented at their developer portal.
  name: Rewardsweb API
  slug: rewardsweb-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rewardsweb/llms/rewardsweb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rewardsweb-llms.txt
- group: auth
  href: https://artifacts.apis.io/rewardsweb/well-known/rewardsweb-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rewardsweb-help-security.txt
- group: agent
  href: https://artifacts.apis.io/rewardsweb/well-known/rewardsweb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rewardsweb-well-known.yml
- group: other
  href: https://artifacts.apis.io/rewardsweb/hosts/rewardsweb-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rewardsweb-hosts.yml
- group: other
  href: https://artifacts.apis.io/rewardsweb/vendors/rewardsweb-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rewardsweb-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.rewardsweb.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://help.rewardsweb.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rewardsweb
- group: auth
  href: https://artifacts.apis.io/rewardsweb/security/rewardsweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rewardsweb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rewardsweb.com
- group: company
  title: ''
  type: Blog
  url: https://www.rewardsweb.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rewardsweb.com/plans-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rewardsweb.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rewardsweb.com/privacy-policy
created: '2026-12-20'
description: Rewardsweb is a platform designed to enhance loyalty programs and merchant sales by creating a seamless ecosystem for earning and redeeming rewards. The company focuses on transforming the loyalty and reward experience, offering features like exclusive access, hyper-targeting, and incentivized engagement for merchants. It provides unlimited redemption options, cashback rewards, and simplified management, aiming to increase member satisfaction and program profitability. The platform emphasizes flexibility, security, and data‑driven insights to benefit merchants, loyalty programs, and users.
image: https://static.wixstatic.com/media/a69f4c_4473a3ffdcb44f1b8e881ad7b7df6d4d%7Emv2.png/v1/fit/w_2500,h_1330,al_c/a69f4c_4473a3ffdcb44f1b8e881ad7b7df6d4d%7Emv2.png
layout: provider
modified: '2026-12-20'
name: Rewardsweb
nav: Providers
network: true
overview: 'Rewardsweb is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Loyalty, Rewards, Platform, and Merchants.


  Rewardsweb''s developer surface includes support, documentation, engineering blog, pricing, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 19.5
      score: 19.0
      weight: 0.15
    base: 16.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 14.3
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rewardsweb Domain Security
  slug: rewardsweb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rewardsweb
tags:
- Loyalty
- Rewards
- Platform
- Merchants
website: https://www.rewardsweb.com
---
