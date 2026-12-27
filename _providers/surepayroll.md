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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/surepayroll/plans/surepayroll-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/surepayroll-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/surepayroll/llms/surepayroll-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surepayroll-llms.txt
- group: agent
  href: https://artifacts.apis.io/surepayroll/well-known/surepayroll-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surepayroll-well-known.yml
- group: other
  href: https://artifacts.apis.io/surepayroll/hosts/surepayroll-hosts.yml
  title: ''
  type: Hosts
  url: hosts/surepayroll-hosts.yml
- group: other
  href: https://artifacts.apis.io/surepayroll/vendors/surepayroll-vendors.yml
  title: ''
  type: Vendors
  url: vendors/surepayroll-vendors.yml
- group: auth
  href: https://artifacts.apis.io/surepayroll/security/surepayroll-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surepayroll-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.surepayroll.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.surepayroll.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.surepayroll.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.surepayroll.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.surepayroll.com/legal/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.surepayroll.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/surepayroll/terms/surepayroll-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/surepayroll-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/surepayroll/privacy/surepayroll-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/surepayroll-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/surepayroll/eligibility/surepayroll-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/surepayroll-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/surepayroll/ai-preferences/surepayroll-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/surepayroll-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/surepayroll/data-license/surepayroll-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/surepayroll-data-license.yml
created: '2026-10-27'
description: SurePayroll, a Paychex brand, provides online payroll and HR services for small businesses, households, and independent contractors. It offers payroll processing, tax filing, benefits administration, 401(k) plans, and compliance tools, aiming to simplify payroll management with affordable pricing and dedicated support.
image: https://cdn.prod.website-files.com/65a823bc36fc91ffafdc2c3e/65c20061319baa5342bd0874_Graph%20Image.png
layout: provider
modified: '2026-10-27'
name: SurePayroll
nav: Providers
network: true
overview: 'SurePayroll is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payroll, Human Resources, Small Business, Paychex, and Cloud Services.


  SurePayroll''s developer surface includes documentation, pricing, and 15 more developer resources.'
plans:
- name: SurePayroll Plans Pricing
  plan_count: 8
  slug: surepayroll-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.8
      score: 15.2
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.06
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SurePayroll Domain Security
  slug: surepayroll-domain-security
  summary_line: TLSv1.3 · DMARC
slug: surepayroll
tags:
- Payroll
- Human Resources
- Small Business
- Paychex
- Cloud Services
website: https://www.surepayroll.com/
---
