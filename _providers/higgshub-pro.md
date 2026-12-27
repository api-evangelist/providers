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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Higgs Hub AI‑assisted email, file, and calendar management.
  name: Higgs Hub API
  slug: higgs-hub-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/higgshub-pro/plans/higgshub-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/higgshub-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/higgshub-pro/llms/higgshub-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/higgshub-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/higgshub-pro/well-known/higgshub-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/higgshub-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/higgshub-pro/hosts/higgshub-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/higgshub-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/higgshub-pro/vendors/higgshub-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/higgshub-pro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://higgshub.pro/terms
- group: operate
  title: ''
  type: Support
  url: https://higgshub.pro/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://higgshub.pro/privacy
- group: start
  title: ''
  type: Login
  url: https://higgshub.pro/sign-in
- group: auth
  href: https://artifacts.apis.io/higgshub-pro/security/higgshub-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/higgshub-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://higgshub.pro/
- group: commercial
  title: ''
  type: Pricing
  url: https://higgshub.pro/pricing
- group: auth
  title: ''
  type: Security
  url: https://higgshub.pro/security
coverage:
  checked: '2026-11-11'
  detail: No OpenAPI or other machine‑readable contract is published; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://api.higgshub.pro/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Higgs Hub provides AI‑assisted email, file, and calendar management. Users sign in with Google or Microsoft accounts and can ask Claude, ChatGPT or compatible assistants to read, draft replies, schedule meetings, retrieve files, and generate quotes, all within their own accounts while keeping a record of actions.
image: https://higgshub.pro/opengraph-image
layout: provider
modified: '2026-11-11'
name: Higgs Hub
nav: Providers
network: true
overview: 'Higgs Hub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email and Calendar.


  Higgs Hub''s developer surface includes support, pricing, and 11 more developer resources.'
plans:
- name: Higgs Hub Plans Pricing
  plan_count: 6
  slug: higgshub-pro-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 20.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 20.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/higgshub-pro/higgshub-pro-2026-12-08T214608.png
security:
- kind: domain-security
  name: Higgs Hub Domain Security
  slug: higgshub-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: higgshub-pro
tags:
- Email
- Calendar
website: https://higgshub.pro/
---
