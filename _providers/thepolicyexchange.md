---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/thepolicyexchange/hosts/thepolicyexchange-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thepolicyexchange-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thepolicyexchange
- group: auth
  href: https://artifacts.apis.io/thepolicyexchange/security/thepolicyexchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thepolicyexchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thepolicyexchange.com/
- group: company
  title: ''
  type: About
  url: https://www.thepolicyexchange.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.thepolicyexchange.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.thepolicyexchange.com/contact
- group: company
  title: ''
  type: Partners
  url: https://www.thepolicyexchange.com/partner
- group: start
  title: ''
  type: Login
  url: https://preowned.thepolicyexchange.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thepolicyexchange.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thepolicyexchange.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-policy-exchange/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/thepolicyexchange
created: '2026-12-23'
description: The Policy Exchange is an Indian insurtech platform for pre-owned life insurance policies, a brand owned and operated by Fairvalue Insurtech Private Limited (Noida). It provides documentation and operational support so policyholders struggling with premiums can avoid lapse or early surrender, offers policy sponsors access to pre-owned policies, and gives insurers retention and technology solutions plus a partner program for distributors. No public developer API or documentation was found on its site.
image: https://www.thepolicyexchange.com/_next/static/media/logo.3t1-qm3oq274h.svg
layout: provider
modified: '2026-12-23'
name: The Policy Exchange
nav: Providers
network: true
overview: 'The Policy Exchange is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Life Insurance, Insurance, and Policy Assignment.


  The Policy Exchange''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: The Policy Exchange Plans Pricing
  plan_count: 0
  slug: thepolicyexchange-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: The Policy Exchange Rate Limits
  slug: thepolicyexchange-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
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
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Policy Exchange Domain Security
  slug: thepolicyexchange-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thepolicyexchange
tags:
- Company
- Insurtech
- Life Insurance
- Insurance
- Policy Assignment
- Financial Services
- India
website: https://www.thepolicyexchange.com/
---
