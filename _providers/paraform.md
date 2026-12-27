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
- group: company
  title: ''
  type: Website
  url: https://paraform.com
- group: company
  title: ''
  type: Blog
  url: https://www.paraform.com/blog
- group: company
  title: ''
  type: About
  url: https://www.paraform.com/about
- group: operate
  title: ''
  type: HelpCenter
  url: https://api.paraform.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.paraform.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.paraform.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paraform.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paraform.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/paraform/security/paraform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paraform-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/paraform/terms/paraform-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paraform-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paraform/privacy/paraform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paraform-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paraform/eligibility/paraform-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paraform-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paraform/ai-preferences/paraform-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paraform-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paraform/data-license/paraform-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paraform-data-license.yml
created: '2026-07-17'
description: Paraform is an agentic hiring marketplace where expert recruiters and custom AI agents work together to fill companies' most important roles. Companies post open roles and work with multiple vetted recruiters from a network of 10,000+ professionals in one place, while Paraform's AI toolkit handles sourcing, candidate matching, CRM, notetaking, and scheduling. The platform charges a listing (subscription) fee to publish roles and a success fee when a hire is made. Paraform does not publish a public developer API; instead it integrates into customers' existing ATS and productivity tools (Ashby, Greenhouse, Slack, Gmail, Calendly, Google Calendar) by consuming those partners' APIs and webhooks to keep candidate, role, and interview status in sync bidirectionally.
image: https://cdn.sanity.io/images/e5ozko3p/production/e4f5df30343c3ff0af78b7c5cef694da86120b9b-2400x1260.jpg?auto=format
layout: provider
modified: '2026-07-20'
name: Paraform
nav: Providers
network: true
overview: 'Paraform is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Talent, and Marketplace.


  Paraform''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 18.8
      score: 11.9
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paraform/paraform-2026-08-07T191406.png
security:
- kind: domain-security
  name: Paraform Domain Security
  slug: paraform-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: paraform
tags:
- Company
- Recruiting
- Hiring
- Talent
- Marketplace
- Human Resources
- AI Agents
- ATS Integration
website: https://paraform.com
---
