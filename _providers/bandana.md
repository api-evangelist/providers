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
  href: https://artifacts.apis.io/bandana/security/bandana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bandana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bandana.com
- group: company
  title: ''
  type: About
  url: https://bandana.com/about
- group: start
  title: ''
  type: EmployerPortal
  url: https://business.bandana.com
- group: other
  title: ''
  type: Resources
  url: https://resources.bandana.com
- group: operate
  title: ''
  type: Support
  url: https://bandana.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://bandana.com/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bandana.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bandana.com/privacy
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/bandana-job-search/id6755500772
- group: commercial
  href: https://artifacts.apis.io/bandana/terms/bandana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bandana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bandana/privacy/bandana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bandana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bandana/eligibility/bandana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bandana-eligibility.yml
created: '2026-07-17'
description: Bandana (operated by Workwise Solutions Inc.) is a two-sided marketplace and job-search platform for hourly and entry-level workers. Job seekers get free tools to find better-paying local jobs with benefits, generate resumes, auto-match to openings via Bandana Apply, and track applications; employers post jobs for free, reach local talent, promote listings across social platforms, and use a built-in ATS or integrate their existing hiring flow. Backed by Craft Ventures and General Catalyst, Bandana operates across California, New York, New Jersey, Connecticut, Chicago, and Washington, D.C. As of this profile Bandana publishes no public developer/API surface — no docs portal, OpenAPI, GitHub organization, or /.well-known discovery documents were found; this record captures its public identity and product links.
image: https://bandana.com/apple-touch-icon.png
layout: provider
modified: '2026-07-18'
name: Bandana
nav: Providers
network: true
overview: 'Bandana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Job, Hiring, and Recruiting.


  Bandana''s developer surface includes support, signup flow, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bandana/bandana-2026-07-25T202339.png
security:
- kind: domain-security
  name: Bandana Domain Security
  slug: bandana-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: bandana
tags:
- Company
- Marketplace
- Job
- Hiring
- Recruiting
- Hourly Workers
- Employment
- Careers
website: https://bandana.com
---
