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
api_count: 1
apis:
- description: Provides advisory training platform APIs (no public machine‑readable contract discovered).
  name: Businest API
  slug: businest-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/businestptyltd/plans/businestptyltd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/businestptyltd-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/businestptyltd/hosts/businestptyltd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/businestptyltd-hosts.yml
- group: auth
  href: https://artifacts.apis.io/businestptyltd/security/businestptyltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/businestptyltd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://businest.enlight.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://businest.enlight.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://businest.enlight.io/privacy
- group: commercial
  href: https://artifacts.apis.io/businestptyltd/terms/businestptyltd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/businestptyltd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/businestptyltd/privacy/businestptyltd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/businestptyltd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/businestptyltd/eligibility/businestptyltd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/businestptyltd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/businestptyltd/data-license/businestptyltd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/businestptyltd-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://businest.enlight.io
  - status: 403
    url: https://equityzen.com/company/businestptyltd
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Businest Pty Ltd provides step‑by‑step monthly advisory training and certification for accountants and bookkeepers, helping them transition into advisory services. Their platform offers various subscription plans, live sessions with accredited experts, and resources aimed at improving client outcomes and business growth.
layout: provider
modified: '2026-10-06'
name: Businestptyltd
nav: Providers
network: true
overview: Businestptyltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting Training, Advisory Services, Bookkeeper Education, Professional Development, and Revenue Growth.
plans:
- name: Businestptyltd Plans Pricing
  plan_count: 4
  slug: businestptyltd-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 16.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/businestptyltd/businestptyltd-2026-11-03T122812.png
security:
- kind: domain-security
  name: Businestptyltd Domain Security
  slug: businestptyltd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: businestptyltd
tags:
- Accounting Training
- Advisory Services
- Bookkeeper Education
- Professional Development
- Revenue Growth
website: https://businest.enlight.io
---
