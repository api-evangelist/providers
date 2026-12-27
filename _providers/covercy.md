---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- group: build
  href: https://artifacts.apis.io/covercy/integrations/covercy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/covercy-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/covercy/plans/covercy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/covercy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/covercy/llms/covercy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/covercy-llms.txt
- group: other
  href: https://artifacts.apis.io/covercy/hosts/covercy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/covercy-hosts.yml
- group: other
  href: https://artifacts.apis.io/covercy/vendors/covercy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/covercy-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.covercy.com/capital-raising/
- group: auth
  href: https://artifacts.apis.io/covercy/security/covercy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covercy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://covercy.com
- group: company
  title: ''
  type: Blog
  url: https://www.covercy.com/articles/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.covercy.com/updates/
- group: company
  title: ''
  type: Newsroom
  url: https://www.covercy.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://help.covercy.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://help.covercy.com/pricing-fees?hsLang=en
- group: build
  title: ''
  type: Integrations
  url: https://www.covercy.com/integrations/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.covercy.com/
- group: start
  title: ''
  type: Login
  url: https://www.covercy.com/log-in/
- group: operate
  title: ''
  type: Contact
  url: https://www.covercy.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.covercy.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.covercy.com/privacy/
- group: other
  title: ''
  type: X
  url: https://twitter.com/CovercyLtd
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/covercy
- group: commercial
  href: https://artifacts.apis.io/covercy/terms/covercy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/covercy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/covercy/privacy/covercy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/covercy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/covercy/compliance/covercy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/covercy-compliance.yml
- group: other
  href: https://artifacts.apis.io/covercy/eligibility/covercy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/covercy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/covercy/ai-preferences/covercy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/covercy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/covercy/data-license/covercy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/covercy-data-license.yml
created: '2026-11-04'
description: 'Covercy is a real estate investment management platform for general partners (GPs). Its Covercy One product brings capital raising, investor management and an investor portal, fund accounting and administration (capital account statements, K-1 tax support), automated distributions, and banking/money movement through Covercy Pay into one command center, with integrations such as Rent Manager. Source: www.covercy.com homepage, title ''Covercy One | One Platform Where Everything Connects''.'
image: https://www.covercy.com/logos/covercy.svg
layout: provider
modified: '2026-11-04'
name: Covercy
nav: Providers
network: true
overview: 'Covercy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Investment Management, Fund Administration, and Investor Relations.


  Covercy''s developer surface includes getting-started guide, engineering blog, changelog, support, pricing, and 22 more developer resources.'
plans:
- name: Covercy Plans Pricing
  plan_count: 4
  slug: covercy-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Covercy Rate Limits
  slug: covercy-rate-limits
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 27.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 26.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Covercy Domain Security
  slug: covercy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: covercy
tags:
- Company
- Real Estate
- Investment Management
- Fund Administration
- Investor Relations
- Payments
- Fintech
- Capital Raising
website: https://covercy.com
---
