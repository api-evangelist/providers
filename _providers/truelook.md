---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
api_count: 1
apis:
- description: TrueLook offers a cloud platform for construction site security; however no public machine‑readable API specification is available.
  name: TrueLook API
  slug: truelook-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.truelook.com/
- group: agent
  href: https://artifacts.apis.io/truelook/llms/truelook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truelook-llms.txt
- group: other
  href: https://artifacts.apis.io/truelook/hosts/truelook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truelook-hosts.yml
- group: other
  href: https://artifacts.apis.io/truelook/vendors/truelook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truelook-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.truelook.com/release-notes
- group: docs
  title: ''
  type: Documentation
  url: https://help.truelook.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/truelook
- group: auth
  href: https://artifacts.apis.io/truelook/security/truelook-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/truelook-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/truelook/security/truelook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truelook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truelook.com/
- group: company
  title: ''
  type: Blog
  url: https://www.truelook.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.truelook.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.truelook.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truelook.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truelook.com/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/truelook/terms/truelook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truelook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truelook/privacy/truelook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truelook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truelook/eligibility/truelook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truelook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/truelook/ai-preferences/truelook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/truelook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/truelook/data-license/truelook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/truelook-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: All attempted OpenAPI spec URLs on truelook.com and its subdomains returned 301 redirects, 404, or 403, and no OpenAPI document was found.
  evidence:
  - status: 301
    url: https://truelook.com/openapi.json
  - status: 404
    url: https://support.truelook.com/openapi.json
  - status: 403
    url: https://trust.truelook.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: TrueLook provides construction site security and intelligence through high-definition cameras, AI-driven analytics, and a cloud platform that delivers live video, time-lapse documentation, PPE detection, and automated alerts. The solution integrates with construction management tools such as Procore, offering remote monitoring, incident reporting, and data-driven insights for owners, contractors, and insurers.
image: https://www.truelook.com/favicon.ico
layout: provider
modified: '2026-10-28'
name: TrueLook
nav: Providers
network: true
overview: 'TrueLook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Security, Artificial Intelligence, Video, and Monitoring.


  TrueLook''s developer surface includes changelog, documentation, engineering blog, support, pricing, and 15 more developer resources.'
plans:
- name: TrueLook Plans Pricing
  plan_count: 0
  slug: truelook-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: TrueLook Rate Limits
  slug: truelook-rate-limits
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.68
  coverage:
    artifact_dirs: 28
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truelook/truelook-2026-11-03T145108.png
security:
- kind: authentication
  name: TrueLook Authentication
  slug: truelook-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: TrueLook Domain Security
  slug: truelook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TrueLook Trust Center
  slug: truelook-trust-center
  summary_line: SOC 2, ISO 27001
slug: truelook
tags:
- Construction
- Security
- Artificial Intelligence
- Video
- Monitoring
- Software-as-a-Service
website: https://truelook.com/
---
