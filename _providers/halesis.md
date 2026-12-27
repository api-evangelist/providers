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
- description: Halesis provides an efficient language model platform for developers, offering chat completions and integration tools.
  name: Halesis API
  slug: halesis-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/halesis/plans/halesis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/halesis-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/halesis/well-known/halesis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/halesis-well-known.yml
- group: other
  href: https://artifacts.apis.io/halesis/hosts/halesis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/halesis-hosts.yml
- group: other
  href: https://artifacts.apis.io/halesis/vendors/halesis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/halesis-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://halesis.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.halesis.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://halesis.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://halesis.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://halesis.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/halesis
- group: auth
  href: https://artifacts.apis.io/halesis/security/halesis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halesis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://halesis.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.halesis.com/api-docs
- group: commercial
  href: https://artifacts.apis.io/halesis/terms/halesis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halesis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halesis/privacy/halesis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halesis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/halesis/eligibility/halesis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halesis-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/halesis/data-license/halesis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/halesis-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: API documentation is a Next.js SPA that returns HTML shells without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.halesis.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-12'
description: 'Halesis is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.halesis.com/website-files/summary_large_image.jpg
layout: provider
modified: '2026-10-12'
name: Halesis
nav: Providers
network: true
overview: 'Halesis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Language Model Platform, Developers, AI Integration, and Chat Completions.


  Halesis'' developer surface includes pricing, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Halesis Plans Pricing
  plan_count: 3
  slug: halesis-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 20.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 23.8
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/halesis/halesis-2026-11-03T133133.png
security:
- kind: domain-security
  name: Halesis Domain Security
  slug: halesis-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: halesis
tags:
- Language Model Platform
- Developers
- AI Integration
- Chat Completions
website: https://halesis.com
---
