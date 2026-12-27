---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- group: commercial
  href: https://artifacts.apis.io/dearest/plans/dearest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dearest-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/dearest/hosts/dearest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dearest-hosts.yml
- group: other
  href: https://artifacts.apis.io/dearest/vendors/dearest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dearest-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dearest/security/dearest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dearest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dearestcare.com
- group: company
  title: ''
  type: About
  url: https://dearestcare.com/en/about
- group: company
  title: ''
  type: Blog
  url: https://dearestcare.com/en/blog
- group: company
  title: ''
  type: Careers
  url: https://dearestcare.com/en/careers
- group: start
  title: ''
  type: SignUp
  url: https://start.dearestcare.com/en/talk-to-an-advocate
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dearestcare.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dearestcare.com/en/privacy-policy
created: '2026-12-15'
description: Dearest (Dearest Care, dearestcare.com) is a US healthcare patient-advocacy service that pairs patients and their families with a dedicated human patient advocate who helps them get appointments, insurance approvals, paperwork and doctor communication handled, manage a new diagnosis or chronic illness, and locate doctors, facilities and medical equipment. The service is covered by most Medicare plans nationwide and is offered in English and Spanish. The company is backed by Bullpen Capital. Its public site does not advertise a developer portal or public API.
image: https://dearestcare.com/icon.svg
layout: provider
modified: '2026-12-15'
name: Dearest
nav: Providers
network: true
overview: 'Dearest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Advocacy, Care Coordination, and Medicare.


  Dearest''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
plans:
- name: Dearest Plans Pricing
  plan_count: 1
  slug: dearest-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Dearest Rate Limits
  slug: dearest-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dearest Domain Security
  slug: dearest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dearest
tags:
- Company
- Healthcare
- Patient Advocacy
- Care Coordination
- Medicare
- Senior Care
website: https://dearestcare.com
---
