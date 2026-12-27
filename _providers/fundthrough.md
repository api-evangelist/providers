---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 1
apis:
- description: Invoice factoring API documented at Fundthrough developer guides.
  name: Fundthrough API
  slug: fundthrough-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://www.fundthrough.com/embedded/guides/
- group: commercial
  href: https://artifacts.apis.io/fundthrough/plans/fundthrough-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundthrough-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fundthrough/llms/fundthrough-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundthrough-llms.txt
- group: other
  href: https://artifacts.apis.io/fundthrough/hosts/fundthrough-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fundthrough-hosts.yml
- group: other
  href: https://artifacts.apis.io/fundthrough/vendors/fundthrough-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fundthrough-vendors.yml
- group: build
  href: https://artifacts.apis.io/fundthrough/packages/fundthrough-packages.yml
  title: ''
  type: SDKs
  url: packages/fundthrough-packages.yml
- group: build
  href: https://artifacts.apis.io/fundthrough/packages/fundthrough-packages.yml
  title: ''
  type: Packages
  url: packages/fundthrough-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fundthrough.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.fundthrough.com/help/
- group: auth
  title: ''
  type: Security
  url: https://www.fundthrough.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.fundthrough.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://invoices.fundthrough.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fundthrough.com/help/getting-started/#help-main
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fundthrough
- group: auth
  href: https://artifacts.apis.io/fundthrough/security/fundthrough-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundthrough-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fundthrough.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fundthrough.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.fundthrough.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundthrough.com/privacy-policy
coverage:
  checked: '2026-12-02'
  detail: Developer guides are HTML pages without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.fundthrough.com/embedded/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Fundthrough provides AI‑powered invoice factoring and financing solutions for businesses across industries, enabling them to receive payment for outstanding invoices within a day. The platform streamlines cash flow, offers transparent pricing, and integrates with accounting systems, helping companies improve liquidity without taking on traditional debt.
image: https://www.fundthrough.com/images/fundthrough-home-image-1536x864.png
layout: provider
modified: '2026-12-02'
name: Fundthrough
nav: Providers
network: true
overview: 'Fundthrough is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Invoice Factoring, Invoice Financing, Cash Flow, Small Business, and Financing.


  Fundthrough''s developer surface includes documentation, support, getting-started guide, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Fundthrough Plans Pricing
  plan_count: 1
  slug: fundthrough-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 24.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 24.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundthrough/fundthrough-2026-12-08T211044.png
security:
- kind: domain-security
  name: Fundthrough Domain Security
  slug: fundthrough-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fundthrough
tags:
- Invoice Factoring
- Invoice Financing
- Cash Flow
- Small Business
- Financing
- AI Platform
- Accounting Integration
website: https://www.fundthrough.com
---
