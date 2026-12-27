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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/payscale/security/payscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payscale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.payscale.com/
- group: company
  title: ''
  type: About
  url: https://www.payscale.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.payscale.com/compensation-trends/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.payscale.com/about/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payscale.com/about/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/payscale/terms/payscale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payscale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payscale/privacy/payscale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payscale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payscale/eligibility/payscale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payscale-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/payscale/data-license/payscale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/payscale-data-license.yml
created: '2026-07-17'
description: PayScale is a compensation intelligence and salary data company that helps organizations and individuals price jobs, benchmark pay, and manage compensation. Its platform combines a Peer Data Ecosystem of daily-refreshed, HRIS-sourced salary data across thousands of organizations and millions of employee records with survey-based and crowdsourced pay data spanning tens of thousands of jobs across many countries. Products include the Payscale Ascent compensation management platform, market pricing and benchmarking datasets (Peer Global, Peer Enhanced, Peer Industry, Peer Markets), pay equity analytics, and consumer-facing salary research tools. This profile was surfaced as a VC-portfolio lead and enriched by the API Evangelist pipeline; PayScale publishes no public developer API, developer portal, or SDKs at this time, so this entry captures company identity, links, and domain-security posture rather than an API surface.
image: https://cdn.prod.website-files.com/678b9f42ff433e48155d0586/6826b33f1bbb33cc0befc00f_payscale-create-confidence-in-your-compensation.png
layout: provider
modified: '2026-07-20'
name: PayScale
nav: Providers
network: true
overview: 'PayScale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compensation, Salary Data, Human Resources, and Benchmarking.


  PayScale''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payscale/payscale-2026-08-07T191654.png
security:
- kind: domain-security
  name: PayScale Domain Security
  slug: payscale-domain-security
  summary_line: TLSv1.3 · DMARC
slug: payscale
tags:
- Company
- Compensation
- Salary Data
- Human Resources
- Benchmarking
- Pay Equity
- Compensation Management
- Workforce Data
website: https://www.payscale.com/
---
