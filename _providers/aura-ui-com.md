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
api_count: 1
apis:
- description: API documentation for Aura UI components (Laravel Blade UI library)
  name: Aura UI API
  slug: aura-ui-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aura-ui-com/plans/aura-ui-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aura-ui-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aura-ui-com/conventions/aura-ui-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aura-ui-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/aura-ui-com/llms/aura-ui-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aura-ui-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aura-ui-com/hosts/aura-ui-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aura-ui-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aura-ui-com/vendors/aura-ui-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aura-ui-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aura-ui.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aura-ui.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://aura-ui.com/pricing
- group: start
  title: ''
  type: Login
  url: https://aura-ui.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://aura-ui.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://aura-ui.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://aura-ui.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://aura-ui.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/aura-ui-com/security/aura-ui-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aura-ui-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aura-ui.com/
- group: commercial
  href: https://artifacts.apis.io/aura-ui-com/terms/aura-ui-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aura-ui-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aura-ui-com/privacy/aura-ui-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aura-ui-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aura-ui-com/eligibility/aura-ui-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aura-ui-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aura-ui-com/data-license/aura-ui-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aura-ui-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Documentation pages are markdown but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 0
    url: https://api.aura-ui.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Aura UI provides a collection of 179 Laravel Blade components for Laravel 12 & 13, Livewire and Tailwind CSS. The MIT‑licensed components include date picker, file upload, autocomplete, calendar, command palette, charts and a WYSIWYG editor. It is installable via Composer without any account or licence key, targeting back‑office developers seeking ready‑made UI building blocks.
image: https://aura-ui.com/og-image.png?v=2
layout: provider
modified: '2026-11-02'
name: Aura UI
nav: Providers
network: true
overview: 'Aura UI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include UI, Laravel, Blade, Components, and Open Source.


  Aura UI''s developer surface includes pricing, documentation, changelog, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Aura UI Plans Pricing
  plan_count: 4
  slug: aura-ui-com-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 27.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aura-ui-com/aura-ui-com-2026-12-08T193303.png
security:
- kind: domain-security
  name: Aura UI Domain Security
  slug: aura-ui-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aura-ui-com
tags:
- UI
- Laravel
- Blade
- Components
- Open Source
website: https://aura-ui.com/
---
