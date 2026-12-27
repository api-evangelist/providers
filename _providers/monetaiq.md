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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Financial data API providing access to company financials, balance sheets, income statements, and cash flow data.
  name: MonetaIQ API
  slug: monetaiq-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/monetaiq/plans/monetaiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monetaiq-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/monetaiq/llms/monetaiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monetaiq-llms.txt
- group: agent
  href: https://artifacts.apis.io/monetaiq/well-known/monetaiq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monetaiq-well-known.yml
- group: other
  href: https://artifacts.apis.io/monetaiq/hosts/monetaiq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monetaiq-hosts.yml
- group: other
  href: https://artifacts.apis.io/monetaiq/vendors/monetaiq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monetaiq-vendors.yml
- group: auth
  href: https://artifacts.apis.io/monetaiq/security/monetaiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monetaiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monetaiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://monetaiq.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://monetaiq.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://monetaiq.com/price/
- group: operate
  title: ''
  type: Support
  url: https://monetaiq.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://monetaiq.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monetaiq.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monetaiq.com/privacy-notice-website/
- group: commercial
  href: https://artifacts.apis.io/monetaiq/terms/monetaiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monetaiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monetaiq/privacy/monetaiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monetaiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monetaiq/eligibility/monetaiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monetaiq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monetaiq/ai-preferences/monetaiq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monetaiq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monetaiq/data-license/monetaiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monetaiq-data-license.yml
created: '2026-10-18'
description: MonetaIQ provides global financial data covering over 400 million private and public companies, offering balance sheets, income statements, cash flow, and P&L information sourced directly from official registries and stock exchanges. Their platform includes a Managed Coverage Platform (MCP), extensive data dictionaries, and API access for seamless integration into financial analysis workflows.
layout: provider
modified: '2026-10-18'
name: MonetaIQ
nav: Providers
network: true
overview: 'MonetaIQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Data, Data Platform, and Analytics.


  MonetaIQ''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
plans:
- name: MonetaIQ Plans Pricing
  plan_count: 4
  slug: monetaiq-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monetaiq/monetaiq-2026-11-03T135829.png
security:
- kind: domain-security
  name: MonetaIQ Domain Security
  slug: monetaiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monetaiq
tags:
- Company
- Financial Data
- Data Platform
- Analytics
website: https://monetaiq.com/
---
