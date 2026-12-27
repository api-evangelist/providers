---
access_model:
  confidence: low
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/polytranslator-com/plans/polytranslator-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polytranslator-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/polytranslator-com/llms/polytranslator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polytranslator-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/polytranslator-com/well-known/polytranslator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polytranslator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/polytranslator-com/hosts/polytranslator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polytranslator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/polytranslator-com/vendors/polytranslator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polytranslator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polytranslator.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polytranslator.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://www.polytranslator.com/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://www.polytranslator.com/developers/
- group: auth
  href: https://artifacts.apis.io/polytranslator-com/security/polytranslator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polytranslator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polytranslator.com/
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are served as JavaScript-rendered single-page apps, preventing machine‑readable extraction.
  evidence:
  - status: 308
    url: https://www.polytranslator.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Polytranslator offers a free AI-powered translation service covering 475 languages, including modern, ancient, classical, and fictional languages. Users can translate text, documents, and speech instantly without signing up. The platform emphasizes privacy, no‑signup usage, and supports a wide range of language pairs for personal and professional needs.
image: https://www.polytranslator.com/api/og/
layout: provider
modified: '2026-11-21'
name: Polytranslator
nav: Providers
network: true
overview: 'Polytranslator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Translation, Free, and No Sign Up.


  Polytranslator''s developer surface includes documentation, API reference, and 9 more developer resources.'
plans:
- name: Polytranslator Plans Pricing
  plan_count: 4
  slug: polytranslator-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Polytranslator Domain Security
  slug: polytranslator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polytranslator-com
tags:
- Company
- Artificial Intelligence
- Translation
- Free
- No Sign Up
website: https://www.polytranslator.com/
---
