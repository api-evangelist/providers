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
- group: other
  href: https://artifacts.apis.io/practo/hosts/practo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/practo-hosts.yml
- group: other
  href: https://artifacts.apis.io/practo/vendors/practo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/practo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.practo.com/company/terms
- group: operate
  title: ''
  type: Support
  url: https://help.practo.com
- group: auth
  title: ''
  type: Security
  url: https://help.practo.com/category/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.practo.com/company/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.practo.com/company/press
- group: other
  title: ''
  type: Leadership
  url: https://www.practo.com/company/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/practo
- group: company
  title: ''
  type: Blog
  url: https://blog.practo.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.practo.com/practo-prime/prime-consult-onboarding/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.practo.com/
- group: auth
  href: https://artifacts.apis.io/practo/security/practo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/practo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.practo.com/
created: '2026-12-19'
description: Practo is a digital health platform that connects patients with doctors, clinics, and hospitals across India. It offers video consultations, appointment booking, online medicine ordering, diagnostic test scheduling, and health information services. The company aims to make quality healthcare affordable and accessible for over a billion people, providing a comprehensive ecosystem for both patients and healthcare providers.
layout: provider
modified: '2026-12-19'
name: Practo
nav: Providers
network: true
overview: 'Practo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Telehealth, Appointment Booking, Digital Health, and India.


  Practo''s developer surface includes support, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 12.1
      score: 14.0
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.94
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Practo Domain Security
  slug: practo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: practo
tags:
- Healthcare
- Telehealth
- Appointment Booking
- Digital Health
- India
website: https://www.practo.com/
---
