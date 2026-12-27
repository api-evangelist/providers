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
- description: Public API for Vitena platform, providing health professional search and booking functionalities.
  name: Vitena API
  slug: vitena-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vitena-care/plans/vitena-care-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vitena-care-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vitena-care/conformance/vitena-care-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vitena-care-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vitena-care/llms/vitena-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitena-care-llms.txt
- group: other
  href: https://artifacts.apis.io/vitena-care/hosts/vitena-care-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vitena-care-hosts.yml
- group: other
  href: https://artifacts.apis.io/vitena-care/vendors/vitena-care-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vitena-care-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vitena.care/en/terms
- group: operate
  title: ''
  type: Support
  url: https://vitena.care/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vitena.care/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vitena.care/en/pricing
- group: start
  title: ''
  type: Login
  url: https://vitena.care/en/portal/login
- group: other
  title: ''
  type: Leadership
  url: https://vitena.care/management
- group: start
  title: ''
  type: GettingStarted
  url: https://vitena.care/help/getting-started
- group: auth
  href: https://artifacts.apis.io/vitena-care/security/vitena-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitena-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vitena.care/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.vitena.care/openapi.json
  - status: 404
    url: https://api.vitena.care/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vitena provides a platform to find and book registered health professionals such as dietitians, dentists, beauty specialists and more. The service offers free tools, does not require an account, and aims to simplify scheduling appointments with qualified practitioners across various health and wellness fields.
image: https://vitena.care/og/consumer-en.jpg
layout: provider
modified: '2026-11-28'
name: Vitena
nav: Providers
network: true
overview: 'Vitena is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Booking, Platform, and Wellness.


  Vitena''s developer surface includes support, pricing, getting-started guide, and 11 more developer resources.'
plans:
- name: Vitena Plans Pricing
  plan_count: 5
  slug: vitena-care-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 23.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vitena Domain Security
  slug: vitena-care-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vitena-care
tags:
- Health
- Booking
- Platform
- Wellness
website: https://vitena.care/
---
