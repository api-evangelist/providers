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
api_count: 0
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.vaza.vote/
- group: auth
  href: https://artifacts.apis.io/vaza/security/vaza-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vaza-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vaza/well-known/vaza-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vaza-security.txt
- group: agent
  href: https://artifacts.apis.io/vaza/well-known/vaza-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vaza-well-known.yml
- group: other
  href: https://artifacts.apis.io/vaza/hosts/vaza-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vaza-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaza/vendors/vaza-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vaza-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vaza/security/vaza-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vaza-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vaza/security/vaza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaza-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaza.vote
- group: start
  title: ''
  type: Login
  url: https://vaza.vote/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://vaza.vote/auth/signup
- group: operate
  title: ''
  type: Support
  url: https://vaza.vote/help-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaza.vote/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaza.vote/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vaza.vote/privacy
- group: learn
  title: ''
  type: DecisionRecourse
  url: https://vaza.vote/privacy
- group: other
  title: ''
  type: AgeAssurance
  url: https://vaza.vote/kyc-aml
coverage:
  checked: '2026-12-24'
  detail: vaza.vote is a Nuxt consumer app whose homepage, help center, terms, privacy, KYC/AML pages and sitemap mention no API, developer docs, SDK or MCP; robots.txt disallows /api/ (the app's private backend), and the only other host seen, dev.vaza.vote, is a Vercel deployment-protection login (its /mcp answers 401 for every path) rather than a published surface.
  evidence:
  - status: 200
    url: https://vaza.vote
  - status: 200
    url: https://vaza.vote/help-center
  - status: 200
    url: https://vaza.vote/sitemap.xml
  - status: 404
    url: https://vaza.vote/llms.txt
  - status: 200
    url: https://dev.vaza.vote
  - status: 401
    url: https://dev.vaza.vote/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'VAZA is a consumer opinion marketplace at vaza.vote, billed as "The World''s First Monetized Opinion Market": users pick a side in head-to-head matchups and brackets, the popular vote takes the pot, and winners are paid out from losers, with creators earning when their matchups perform. Deposits, identity verification and payouts run through Whop. VAZA is backed by Bullpen Capital. It publishes no public developer API, OpenAPI, SDK or MCP server; its only machine-facing surfaces are a security.txt and a sitemap.'
image: https://vaza.vote/images/og-card.png
layout: provider
modified: '2026-12-24'
name: VAZA
nav: Providers
network: true
overview: 'VAZA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Opinion Market, Polling, and Voting.


  VAZA''s developer surface includes documentation, signup flow, support, and 14 more developer resources.'
plans:
- name: VAZA Plans Pricing
  plan_count: 0
  slug: vaza-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: VAZA Rate Limits
  slug: vaza-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 15.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VAZA Domain Security
  slug: vaza-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VAZA Vulnerability Disclosure
  slug: vaza-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vaza
tags:
- Company
- Consumer
- Opinion Market
- Polling
- Voting
- Creator Economy
- Social
website: https://vaza.vote
---
