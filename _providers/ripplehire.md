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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ripplehire.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ripplehire.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://ripplehire.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.ripplehire.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.ripplehire.com/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ripplehire.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ripplehire.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.ripplehire.com/schedule-demo
- group: auth
  href: https://artifacts.apis.io/ripplehire/security/ripplehire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ripplehire-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ripplehire/terms/ripplehire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ripplehire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ripplehire/privacy/ripplehire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ripplehire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ripplehire/compliance/ripplehire-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ripplehire-compliance.yml
- group: other
  href: https://artifacts.apis.io/ripplehire/eligibility/ripplehire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ripplehire-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ripplehire/data-license/ripplehire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ripplehire-data-license.yml
created: '2026-07-17'
description: RippleHire is an enterprise, AI-powered talent acquisition and Applicant Tracking System (ATS) that automates recruitment workflows end to end - demand creation, sourcing, employee referrals, candidate management, interviews, offers, and onboarding. Built on behavioral science, AI agents, and no-code configuration, it helps large organizations hire faster at scale across 50+ countries. Its RHConnect framework provides API-first and no-code integrations with HRMS, job boards, communication, and assessment tools. RippleHire is a portfolio company of 500 Global, added to the API Evangelist network and enriched by the pipeline.
image: https://www.ripplehire.com/hubfs/Header%20Assets/logo.svg
layout: provider
modified: '2026-10-06'
name: RippleHire
nav: Providers
network: true
overview: 'RippleHire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Applicant Tracking, Human Resources, and Hiring.


  RippleHire''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 16.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.25
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ripplehire/ripplehire-2026-09-02T153848.png
security:
- kind: domain-security
  name: RippleHire Domain Security
  slug: ripplehire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RippleHire Trust Center
  slug: ripplehire-trust-center
  summary_line: ISO 27001:2013, SOC 2 Type II, GDPR, CCPA
slug: ripplehire
tags:
- Company
- Recruiting
- Applicant Tracking
- Human Resources
- Hiring
- Employee Referrals
- Talent Acquisition
- Onboarding
website: https://ripplehire.com
---
