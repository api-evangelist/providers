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
- description: Imagcon provides an AI-powered app icon generator API. Documentation pages are available but no machine‑readable contract was found.
  name: Imagcon API
  slug: imagcon-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/imagcon-app/plans/imagcon-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imagcon-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/imagcon-app/llms/imagcon-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagcon-app-llms.txt
- group: other
  href: https://artifacts.apis.io/imagcon-app/hosts/imagcon-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imagcon-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/imagcon-app/vendors/imagcon-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imagcon-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/imagcon-app/security/imagcon-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagcon-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagcon.app/
- group: docs
  title: ''
  type: APIReference
  url: https://imagcon.app/api-keys
- group: start
  title: ''
  type: GettingStarted
  url: https://imagcon.app/ai-guide
- group: commercial
  title: ''
  type: Pricing
  url: https://imagcon.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagcon.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagcon.app/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://imagcon.app/blog
coverage:
  checked: '2026-11-12'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://imagcon.app/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Imagcon provides an AI-powered app icon generator for progressive web apps, iOS, Android, and Flutter. Users can create custom icons with AI, offering a free lifetime generation and paid credit packs for additional images. The platform includes features like lighthouse packs, cropping, drawing, text overlay, and resizing, supporting all sizes and splash screens. It aims to simplify branding for developers and designers with a seamless API for icon creation.
image: https://imagcon.app/og-image.png
layout: provider
modified: '2026-11-12'
name: Imagcon
nav: Providers
network: true
overview: 'Imagcon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Icon, Generator, Developer Tools, and Imagcon.


  Imagcon''s developer surface includes API reference, getting-started guide, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Imagcon Plans Pricing
  plan_count: 4
  slug: imagcon-app-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imagcon-app/imagcon-app-2026-12-08T220033.png
security:
- kind: domain-security
  name: Imagcon Domain Security
  slug: imagcon-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: imagcon-app
tags:
- Artificial Intelligence
- Icon
- Generator
- Developer Tools
- Imagcon
website: https://imagcon.app/
---
