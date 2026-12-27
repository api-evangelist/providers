---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/quotabook/plans/quotabook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quotabook-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quotabook/conformance/quotabook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quotabook-conformance.yml
- group: other
  href: https://artifacts.apis.io/quotabook/hosts/quotabook-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quotabook-hosts.yml
- group: build
  href: https://artifacts.apis.io/quotabook/integrations/quotabook-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quotabook-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/quotabook/security/quotabook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotabook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quotabook.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://quotabook.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.quotabook.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quotabook.com/docs/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quotabook.com/docs/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quotabook
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/quotalab
- group: company
  title: ''
  type: Blog
  url: https://blog.naver.com/quotabook
- group: operate
  title: ''
  type: Support
  url: https://quotabook.com/eng/resources/guide
- group: other
  title: ''
  type: Subprocessors
  url: https://quotabook.com/docs/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://quotabook.com/docs/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://quotabook.com/docs/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: QuotaBook's own site (quotabook.com, its sitemap, pricing and guide pages) links no developer docs or API reference, api.quotabook.com answers 404 at its root, and its GitHub org holds only forks and utility scripts with no contract.
  evidence:
  - status: 200
    url: https://www.quotabook.com/en
  - status: 200
    url: https://quotabook.com/sitemap.xml
  - status: 404
    url: https://api.quotabook.com/
  - status: 404
    url: https://quotabook.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'QuotaBook (쿼타북), operated by QuotaLab Inc. (쿼타랩 주식회사) in Seoul, is a Y Combinator-backed equity management platform for companies and investors: cap table and shareholder registry management, investment and capital-increase documents, electronic board and shareholder resolutions, stock option and stock award administration, investor relations reporting, and fund and portfolio management for venture investors, alongside IPO and stock-compensation consulting. It publishes no public developer API.'
image: https://framerusercontent.com/assets/HaWMDmhsUoU0cqK1VeS9wvwXPXM.png
layout: provider
modified: '2026-12-23'
name: QuotaBook
nav: Providers
network: true
overview: 'QuotaBook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cap Table, Equity Management, Stock Options, and Venture Capital.


  QuotaBook''s developer surface includes pricing, engineering blog, support, and 14 more developer resources.'
plans:
- name: QuotaBook Plans Pricing
  plan_count: 6
  slug: quotabook-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 21.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QuotaBook Domain Security
  slug: quotabook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quotabook
tags:
- Company
- Cap Table
- Equity Management
- Stock Options
- Venture Capital
- Fintech
- South Korea
website: https://www.quotabook.com/en
---
