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
  href: https://artifacts.apis.io/measurequick/plans/measurequick-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/measurequick-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/measurequick/llms/measurequick-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/measurequick-llms.txt
- group: other
  href: https://artifacts.apis.io/measurequick/hosts/measurequick-hosts.yml
  title: ''
  type: Hosts
  url: hosts/measurequick-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.measurequick.com/portal/en/kb/articles/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.measurequick.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://measurequick.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://measurequick.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://measurequick.com/documentation/
- group: operate
  title: ''
  type: ChangeLog
  url: https://measurequick.com/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://measurequick.com/getting-started-with-static-pressure-diagnostics/
- group: auth
  href: https://artifacts.apis.io/measurequick/security/measurequick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/measurequick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://measurequick.com/
- group: commercial
  href: https://artifacts.apis.io/measurequick/terms/measurequick-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/measurequick-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/measurequick/eligibility/measurequick-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/measurequick-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/measurequick/ai-preferences/measurequick-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/measurequick-ai-preferences.yml
coverage:
  checked: '2026-10-28'
  detail: Documentation pages are HTML shells requiring JavaScript rendering, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://measurequick.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: measureQuick provides a residential HVAC commissioning platform that reads technician probes, scores systems against live conditions, and generates trusted reports. It supports over 80 tools across 17 brands, offering free and paid plans with advanced diagnostics, cloud dashboards, and training resources.
image: https://cms.measurequick.com/assets/95493d58-d6cb-4afe-8566-d9876432a02d?width=1200&quality=80&format=jpg
layout: provider
modified: '2026-10-28'
name: measureQuick
nav: Providers
network: true
overview: 'measureQuick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HVAC, Diagnostics, Residential, and Software.


  measureQuick''s developer surface includes support, pricing, documentation, changelog, getting-started guide, and 10 more developer resources.'
plans:
- name: measureQuick Plans Pricing
  plan_count: 2
  slug: measurequick-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 21.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/measurequick/measurequick-2026-11-03T135416.png
security:
- kind: domain-security
  name: measureQuick Domain Security
  slug: measurequick-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: measurequick
tags:
- Company
- HVAC
- Diagnostics
- Residential
- Software
website: https://measurequick.com/
---
