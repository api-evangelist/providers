---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/usebeam-co/plans/usebeam-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usebeam-co-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/usebeam-co/hosts/usebeam-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usebeam-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/usebeam-co/vendors/usebeam-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usebeam-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trybeam.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.trybeam.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trybeam.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trybeam.com/pricing
- group: auth
  href: https://artifacts.apis.io/usebeam-co/security/usebeam-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usebeam-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usebeam.co/
- group: commercial
  href: https://artifacts.apis.io/usebeam-co/terms/usebeam-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usebeam-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usebeam-co/privacy/usebeam-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usebeam-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usebeam-co/eligibility/usebeam-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usebeam-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/usebeam-co/ai-preferences/usebeam-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/usebeam-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/usebeam-co/data-license/usebeam-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/usebeam-co-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.usebeam.co/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Beam provides construction and financial management software that helps teams estimate, invoice, and manage projects efficiently. The platform offers tools for budgeting, cost tracking, and resource allocation, enabling contractors and owners to streamline workflows and improve financial visibility across the project lifecycle.
image: https://cdn.prod.website-files.com/64ae8206e4312cd55025a802/6664e4d0b1faf5a471102480_og_image.png
layout: provider
modified: '2026-10-21'
name: Beam
nav: Providers
network: true
overview: 'Beam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Finance, Software, Project Management, and Software-as-a-Service.


  Beam''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: Beam Plans Pricing
  plan_count: 3
  slug: usebeam-co-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.66
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/usebeam-co/usebeam-co-2026-11-03T145519.png
security:
- kind: domain-security
  name: Beam Domain Security
  slug: usebeam-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usebeam-co
tags:
- Construction
- Finance
- Software
- Project Management
- Software-as-a-Service
website: https://www.usebeam.co/
---
