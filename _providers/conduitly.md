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
  href: https://artifacts.apis.io/conduitly/plans/conduitly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conduitly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/conduitly/conformance/conduitly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conduitly-conformance.yml
- group: other
  href: https://artifacts.apis.io/conduitly/hosts/conduitly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conduitly-hosts.yml
- group: other
  href: https://artifacts.apis.io/conduitly/vendors/conduitly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conduitly-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.conduitly.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.conduitly.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.conduitly.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.conduitly.com/category/4-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.conduitly.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conduitly
- group: auth
  href: https://artifacts.apis.io/conduitly/security/conduitly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conduitly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conduitly.com/
- group: commercial
  href: https://artifacts.apis.io/conduitly/terms/conduitly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conduitly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conduitly/privacy/conduitly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conduitly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conduitly/eligibility/conduitly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/conduitly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/conduitly/ai-preferences/conduitly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/conduitly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/conduitly/data-license/conduitly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/conduitly-data-license.yml
created: '2026-10-20'
description: Conduitly provides a platform that connects and automates data flow between business applications. It enables companies to integrate various SaaS tools, automate repetitive tasks, and streamline workflows without manual data entry. By offering a wide range of integrations across HR, payroll, sales, marketing, and more, Conduitly helps businesses reduce busywork, improve efficiency, and focus on core activities. The service includes customizable automation, a marketplace of pre-built connectors, and tools for building custom integrations, aiming to accelerate work and eliminate duplicate data entry.
layout: provider
modified: '2026-10-20'
name: Conduitly
nav: Providers
network: true
overview: 'Conduitly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Automation, Workflows, and Business Software.


  Conduitly''s developer surface includes support, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: Conduitly Plans Pricing
  plan_count: 8
  slug: conduitly-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 12.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 35.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conduitly/conduitly-2026-11-03T125051.png
security:
- kind: domain-security
  name: Conduitly Domain Security
  slug: conduitly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conduitly
tags:
- Integration
- Automation
- Workflows
- Business Software
website: https://conduitly.com/
---
