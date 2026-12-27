---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/stakeproperties/plans/stakeproperties-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stakeproperties-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stakeproperties/llms/stakeproperties-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stakeproperties-llms.txt
- group: auth
  href: https://artifacts.apis.io/stakeproperties/well-known/stakeproperties-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stakeproperties-help-security.txt
- group: agent
  href: https://artifacts.apis.io/stakeproperties/well-known/stakeproperties-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stakeproperties-well-known.yml
- group: other
  href: https://artifacts.apis.io/stakeproperties/hosts/stakeproperties-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stakeproperties-hosts.yml
- group: other
  href: https://artifacts.apis.io/stakeproperties/vendors/stakeproperties-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stakeproperties-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.getstake.com/
- group: auth
  href: https://artifacts.apis.io/stakeproperties/security/stakeproperties-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stakeproperties-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getstake.com
- group: company
  title: ''
  type: Blog
  url: https://blog.getstake.com/
- group: operate
  title: ''
  type: Support
  url: https://help.getstake.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getstake.com/
- group: start
  title: ''
  type: SignUp
  url: https://getstake.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.getstake.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getstake.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getstake.com/legal/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/GetStake
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stake/
coverage:
  checked: '2026-12-24'
  detail: getstake.com is a consumer fractional real-estate investing app (web + mobile); its site, sitemap and 316-article help-center llms.txt name no API, developer portal or integration, and contract probes on getstake.com, api.getstake.com, app., blog. and help. hosts found no OpenAPI, AsyncAPI or GraphQL.
  evidence:
  - status: 200
    url: https://getstake.com
  - status: 200
    url: https://help.getstake.com/llms.txt
  - status: 404
    url: https://getstake.com/developers
  - status: 404
    url: https://getstake.com/api
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Stake (Stake Properties Limited) is a fractional real estate investment platform that lets investors worldwide buy shares in income-generating properties in Dubai and Saudi Arabia, starting from small minimum amounts. Stake Properties Limited is regulated by the Dubai Financial Services Authority (DFSA) as an operator of a property investment crowdfunding platform, and Stake is also regulated by the Capital Markets Authority (CMA) in Saudi Arabia. Investors use its web and mobile apps to browse deals, earn rental income and track their portfolio.
image: https://framerusercontent.com/assets/jpEIprCba7pDRnLM9yabxcHRA.png
layout: provider
modified: '2026-12-24'
name: Stake
nav: Providers
network: true
overview: 'Stake is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Fractional Ownership, Property Investment, and Crowdfunding.


  Stake''s developer surface includes documentation, engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: Stake Plans Pricing
  plan_count: 8
  slug: stakeproperties-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 23.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stake Domain Security
  slug: stakeproperties-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stakeproperties
tags:
- Company
- Real Estate
- Fractional Ownership
- Property Investment
- Crowdfunding
- Fintech
- PropTech
- Dubai
- Saudi Arabia
website: https://getstake.com
---
