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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Career Rift platform, documented on the features page.
  name: Career Rift API
  slug: career-rift-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/careerrift-com/plans/careerrift-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/careerrift-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/careerrift-com/conformance/careerrift-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/careerrift-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/careerrift-com/well-known/careerrift-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/careerrift-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/careerrift-com/hosts/careerrift-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careerrift-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/careerrift-com/vendors/careerrift-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careerrift-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://careerrift.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careerrift.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://careerrift.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://careerrift.com/extension/changelog
- group: auth
  href: https://artifacts.apis.io/careerrift-com/security/careerrift-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careerrift-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careerrift.com/
- group: commercial
  href: https://artifacts.apis.io/careerrift-com/terms/careerrift-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careerrift-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careerrift-com/privacy/careerrift-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careerrift-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/careerrift-com/eligibility/careerrift-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/careerrift-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/careerrift-com/ai-preferences/careerrift-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/careerrift-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/careerrift-com/data-license/careerrift-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/careerrift-com-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec found on any discovered host.
  evidence:
  - status: 404
    url: https://api.careerrift.com/openapi.json
  - status: 404
    url: https://api.careerrift.com/openapi.yaml
  - status: 307
    url: https://app.careerrift.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Career Rift is a job application tracker and job search organizer that consolidates all your applications onto a single board. It integrates with email and calendar to auto‑update application status, supports major job boards, and offers AI‑assisted interview preparation. The platform is free to start and aims to replace cumbersome spreadsheets with a unified workspace.
image: https://careerrift.com/og.png
layout: provider
modified: '2026-11-03'
name: Career Rift
nav: Providers
network: true
overview: 'Career Rift is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job Search, Productivity, Artificial Intelligence, and Software-as-a-Service.


  Career Rift''s developer surface includes pricing, changelog, and 14 more developer resources.'
plans:
- name: Career Rift Plans Pricing
  plan_count: 5
  slug: careerrift-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.45
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 23.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Career Rift Domain Security
  slug: careerrift-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: careerrift-com
tags:
- Company
- Job Search
- Productivity
- Artificial Intelligence
- Software-as-a-Service
- Careers
website: https://careerrift.com/
---
