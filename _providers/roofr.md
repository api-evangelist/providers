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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://roofr.com
- group: commercial
  title: ''
  type: Pricing
  url: https://roofr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://roofr.com/blog
- group: operate
  title: ''
  type: Support
  url: https://roofrhelp.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://roofr.com/register
- group: start
  title: ''
  type: Login
  url: https://roofr.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roofr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roofr.com/privacy
- group: auth
  href: https://artifacts.apis.io/roofr/security/roofr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roofr-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/roofr/terms/roofr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roofr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roofr/privacy/roofr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roofr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roofr/eligibility/roofr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roofr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roofr/ai-preferences/roofr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roofr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roofr/data-license/roofr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roofr-data-license.yml
created: '2026-07-17'
description: 'Roofr is an all-in-one roofing software and CRM built for roofing contractors, bundling aerial roof measurement reports, an instant online estimator, digital proposals with e-signature, integrated payments, material ordering, a job calendar, and pipeline/CRM tooling into one platform to help roofers win, run, and close jobs. Roofr does not publish a public developer API or self-serve documentation: the only API key it issues (under Settings and Integrations) exists to connect Roofr to Zapier, and any broader programmatic access is sales-gated behind a demo. Automation for external systems is delivered primarily through Zapier triggers (new Instant Estimator lead, proposal signed, proposal marked lost) rather than a documented REST API. Roofr is a portfolio company of Bullpen Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roofr.png
layout: provider
modified: '2026-07-21'
name: Roofr
nav: Providers
network: true
overview: 'Roofr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Roofing, Construction, and CRM.


  Roofr''s developer surface includes pricing, engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roofr/roofr-2026-09-02T154112.png
security:
- kind: domain-security
  name: Roofr Domain Security
  slug: roofr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roofr
tags:
- Company
- Software-as-a-Service
- Roofing
- Construction
- CRM
- Proposals
- Payments
- Field Service Management
- Contractor Software
website: https://roofr.com
---
