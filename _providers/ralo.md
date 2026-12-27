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
api_count: 1
apis:
- description: 'Unauthenticated machine-readable mortgage rate data published by Ralo: a JSON snapshot comparing Ralo''s 30-year fixed rate with the Freddie Mac PMMS market average by week, a weekly rate index CSV, a '
  name: Ralo Rate Index Data Feeds
  slug: ralo-rate-index-data-feeds
artifact_total: 5
common:
- group: other
  title: ''
  type: Leadership
  url: https://www.ralo.com/team/helly-shah
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.ralo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ralo.com/
- group: agent
  href: https://artifacts.apis.io/ralo/llms/ralo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ralo-llms.txt
- group: auth
  href: https://artifacts.apis.io/ralo/well-known/ralo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ralo-security.txt
- group: agent
  href: https://artifacts.apis.io/ralo/well-known/ralo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ralo-well-known.yml
- group: other
  href: https://artifacts.apis.io/ralo/hosts/ralo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ralo-hosts.yml
- group: other
  href: https://artifacts.apis.io/ralo/vendors/ralo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ralo-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.ralo.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ralo.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.ralo.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ralo.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ralo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.ralo.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.ralo.com/faq
- group: company
  title: ''
  type: Careers
  url: https://www.ralo.com/careers
- group: start
  title: ''
  type: Login
  url: https://portal.ralo.com/login
- group: start
  title: ''
  type: SignUp
  url: https://portal.ralo.com/signup
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.ralo.com/security
- group: company
  title: ''
  type: About
  url: https://www.ralo.com/about
- group: other
  title: ''
  type: Licensing
  url: https://www.ralo.com/licensing
- group: auth
  href: https://artifacts.apis.io/ralo/security/ralo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ralo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ralo/security/ralo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ralo-domain-security.yml
created: '2026-12-23'
description: 'Ralo (Ralo Corporation, NMLS #2751459) is a Y Combinator-backed, AI-driven licensed mortgage broker (not a lender) that compares loan options across multiple lenders and passes savings to borrowers through a thin-commission model, licensed in California, Colorado, Florida and Texas. Beyond its borrower portal, Ralo publishes unauthenticated machine-readable mortgage rate data feeds: a Ralo-vs-market rate index snapshot in JSON plus weekly rate index, daily city/county rate index and ARM index CSV files, all advertised in its llms.txt.'
image: https://www.ralo.com/images/preview_image
layout: provider
modified: '2026-12-23'
name: Ralo
nav: Providers
network: true
overview: 'Ralo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Real Estate, Fintech, and Lending.


  Ralo''s developer surface includes documentation, engineering blog, support, FAQ, signup flow, and 18 more developer resources.'
plans:
- name: Ralo Plans Pricing
  plan_count: 0
  slug: ralo-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Ralo Rate Limits
  slug: ralo-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 13.3
      score: 20.3
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 87.5
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ralo Domain Security
  slug: ralo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ralo Vulnerability Disclosure
  slug: ralo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ralo
tags:
- Company
- Mortgage
- Real Estate
- Fintech
- Lending
- Rates
- Open Data
- Artificial Intelligence
website: https://www.ralo.com/
---
