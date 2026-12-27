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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.userank.com/security
- group: design
  href: https://artifacts.apis.io/rank-formerly-moni/conformance/rank-formerly-moni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rank-formerly-moni-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rank-formerly-moni/well-known/rank-formerly-moni-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rank-formerly-moni-well-known.yml
- group: other
  href: https://artifacts.apis.io/rank-formerly-moni/hosts/rank-formerly-moni-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rank-formerly-moni-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.userank.com/security
- group: auth
  href: https://artifacts.apis.io/rank-formerly-moni/security/rank-formerly-moni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rank-formerly-moni-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rank-formerly-moni/security/rank-formerly-moni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rank-formerly-moni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.userank.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.userank.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.userank.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.userank.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.userank.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Rank is a consumer savings and investment app (Rank Microfinance Bank, Nigeria) whose site, sitemap and blog name no API, developer docs or SDK; the only sibling host, support.userank.com, is a Zoho Desk staff sign-in, and api.userank.com served no contract.
  evidence:
  - status: 200
    url: https://www.userank.com/
  - status: 200
    url: https://www.userank.com/sitemap.xml
  - status: 404
    url: https://www.userank.com/llms.txt
  - status: 200
    url: https://support.userank.com/support/HomePage.do
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rank (formerly Moni Africa) is a Nigerian community-finance app operated by Rank Microfinance Bank Limited, licensed by the Central Bank of Nigeria. It offers savings products (Reserve, Goals, Flex), rotating contribution circles (ajo/esusu) called Circles, group savings communities called Tribe, and expert-managed investment portfolios. Moni rebranded as Rank in November 2025. Rank is a consumer mobile app and publishes no public developer API, documentation or SDKs.
image: https://d1gnv2hlf8xjpe.cloudfront.net/RankOG_avi.jpg_rxbch6.jpg
layout: provider
modified: '2026-12-23'
name: Rank
nav: Providers
network: true
overview: 'Rank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Savings, Investing, and Microfinance.


  Rank''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Rank Plans Pricing
  plan_count: 0
  slug: rank-formerly-moni-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Rank Rate Limits
  slug: rank-formerly-moni-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    base: 14.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rank Domain Security
  slug: rank-formerly-moni-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Rank Trust Center
  slug: rank-formerly-moni-trust-center
  summary_line: PCI DSS
slug: rank-formerly-moni
tags:
- Company
- Fintech
- Savings
- Investing
- Microfinance
- Nigeria
- Consumer Finance
website: https://www.userank.com/
---
