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
  href: https://artifacts.apis.io/aimyear-com/hosts/aimyear-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aimyear-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimyear-com/vendors/aimyear-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aimyear-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimyear.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimyear.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/aimyear-com/security/aimyear-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimyear-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimyear.com/
- group: company
  title: ''
  type: Blog
  url: https://aimyear.com/blog.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aimyear.com/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://aimyear.com/guide.html
- group: commercial
  href: https://artifacts.apis.io/aimyear-com/terms/aimyear-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aimyear-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aimyear-com/privacy/aimyear-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aimyear-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aimyear-com/eligibility/aimyear-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aimyear-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aimyear-com/ai-preferences/aimyear-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aimyear-com-ai-preferences.yml
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on discovered API hosts.
  evidence:
  - status: 404
    url: https://api.aimyear.com/openapi.json
  - status: 404
    url: https://api.aimyear.com/openapi.yaml
  - status: 404
    url: https://api.aimyear.com/swagger.json
  - status: 404
    url: https://api.aimyear.com/v1/openapi.json
  - status: 404
    url: https://api.aimyear.com/api-docs
  - status: 404
    url: https://api.aimyear.com/docs
  - status: 404
    url: https://api.aimyear.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AimYear provides an AI‑agent‑integrated goal‑tracking platform that helps founders break down yearly objectives into daily actionable steps. The free tier offers basic tracking, while Pro plans add advanced analytics and priority support. It runs inside popular AI agents like Claude, enabling seamless workflow integration. AimYear aims to turn ambitious visions into measurable progress, fostering accountability and transparent time‑spending records.
layout: provider
modified: '2026-11-01'
name: AimYear
nav: Providers
network: true
overview: 'AimYear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, Artificial Intelligence, Goal Tracking, Startups, and Free Tier.


  AimYear''s developer surface includes engineering blog, pricing, getting-started guide, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aimyear-com/aimyear-com-2026-12-08T092213.png
security:
- kind: domain-security
  name: AimYear Domain Security
  slug: aimyear-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimyear-com
tags:
- Productivity
- Artificial Intelligence
- Goal Tracking
- Startups
- Free Tier
website: https://aimyear.com/
---
