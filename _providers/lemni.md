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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at Lemni Docs, but no machine‑readable contract found.
  name: Lemni API
  slug: lemni-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lemni/plans/lemni-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lemni-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lemni/changelog/lemni-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lemni-changelog.yml
- group: design
  href: https://artifacts.apis.io/lemni/conformance/lemni-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lemni-conformance.yml
- group: other
  href: https://artifacts.apis.io/lemni/hosts/lemni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lemni-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lemni.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.lemni.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lemni.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lemni.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lemni
- group: docs
  title: ''
  type: Documentation
  url: https://www.lemni.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.lemni.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.lemni.com/blog
- group: auth
  href: https://artifacts.apis.io/lemni/security/lemni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lemni.com/
- group: commercial
  href: https://artifacts.apis.io/lemni/terms/lemni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lemni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lemni/privacy/lemni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lemni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lemni/eligibility/lemni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lemni-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lemni/data-license/lemni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lemni-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Docs are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://www.lemni.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Lemni provides a platform to set up custom AI agents quickly, enabling businesses to personalize customer interactions across channels such as phone, email, and proactive outreach. The service promises to scale interactions without increasing headcount, offering a free trial and emphasizing ease of deployment for enterprises seeking to enhance support and engagement.
image: https://framerusercontent.com/images/IW4lA3BsX0eWCvbLZ7DqGIcvrvk.png
layout: provider
modified: '2026-10-29'
name: Lemni
nav: Providers
network: true
overview: 'Lemni is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Engagement, Software-as-a-Service, Automation, and Platform.


  Lemni''s developer surface includes changelog, support, pricing, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Lemni Plans Pricing
  plan_count: 1
  slug: lemni-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 24.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lemni/lemni-2026-11-03T134808.png
security:
- kind: domain-security
  name: Lemni Domain Security
  slug: lemni-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lemni
tags:
- Artificial Intelligence
- Customer Engagement
- Software-as-a-Service
- Automation
- Platform
website: https://www.lemni.com/
---
