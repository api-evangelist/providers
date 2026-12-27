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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/carbonfact/llms/carbonfact-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carbonfact-llms.txt
- group: auth
  href: https://artifacts.apis.io/carbonfact/well-known/carbonfact-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/carbonfact-api-security.txt
- group: agent
  href: https://artifacts.apis.io/carbonfact/well-known/carbonfact-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carbonfact-well-known.yml
- group: other
  href: https://artifacts.apis.io/carbonfact/hosts/carbonfact-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbonfact-hosts.yml
- group: other
  href: https://artifacts.apis.io/carbonfact/vendors/carbonfact-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carbonfact-vendors.yml
- group: commercial
  href: https://www.carbonfact.com/terms-of-services
  title: ''
  type: TermsOfService
  url: https://www.carbonfact.com/terms-of-services?__hstc=205882892.7da04711697251d9d0800b59e4f32afd.1736425076599.1755498415285.1755500343019.9&__hssc=205882892.1.1755500343019&__hsfp=4174588817
- group: auth
  title: ''
  type: Security
  url: https://www.carbonfact.com/security
- group: commercial
  href: https://www.carbonfact.com/privacy-policy
  title: ''
  type: PrivacyPolicy
  url: https://www.carbonfact.com/privacy-policy?__hstc=205882892.7da04711697251d9d0800b59e4f32afd.1736425076599.1755498415285.1755500343019.9&__hssc=205882892.1.1755500343019&__hsfp=4174588817
- group: docs
  title: ''
  type: Documentation
  url: https://docs.carbonfact.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carbonfact
- group: auth
  href: https://artifacts.apis.io/carbonfact/security/carbonfact-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/carbonfact-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/carbonfact/security/carbonfact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbonfact-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carbonfact.com
- group: company
  title: ''
  type: Blog
  url: https://www.carbonfact.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.carbonfact.com/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.carbonfact.com/mcp
  - status: 403
    url: https://www.carbonfact.com/mcp
  - status: 200
    url: http://www.carbonfact.com
  reason: partner-login
  state: gated
created: '2026-12-13'
description: Carbonfact provides a sustainability platform for apparel and footwear brands, offering automated carbon accounting, lifecycle assessments, and reporting tools. Their solution automates data ingestion, generates audit‑ready reports across multiple frameworks, and integrates with existing tools to help companies measure, reduce, and communicate their greenhouse‑gas emissions. The platform also supports digital product passports, eco‑score calculations, and science‑based target planning, aiming to drive transparent, data‑driven decarbonization in the fashion industry.
image: https://www.carbonfact.com/hubfs/Thumbnail-HP-1.png
layout: provider
modified: '2026-12-13'
name: Carbonfact
nav: Providers
network: true
overview: 'Carbonfact is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, Carbon Accounting, Fashion Tech, and ESG.


  Carbonfact''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 19.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Carbonfact Domain Security
  slug: carbonfact-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Carbonfact Trust Center
  slug: carbonfact-trust-center
  summary_line: trust center published
slug: carbonfact
tags:
- Company
- Sustainability
- Carbon Accounting
- Fashion Tech
- ESG
website: https://www.carbonfact.com
---
