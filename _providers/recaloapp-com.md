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
- description: Recalo provides a personal memory platform with AI-powered organization, accessible via its MCP server and documented guides.
  name: Recalo API
  slug: recalo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/recaloapp-com/plans/recaloapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recaloapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/recaloapp-com/conformance/recaloapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/recaloapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/recaloapp-com/llms/recaloapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recaloapp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/recaloapp-com/well-known/recaloapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recaloapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/recaloapp-com/hosts/recaloapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recaloapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/recaloapp-com/vendors/recaloapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recaloapp-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://recaloapp.com/connect/
- group: auth
  href: https://artifacts.apis.io/recaloapp-com/security/recaloapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recaloapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recaloapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://recaloapp.com/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://recaloapp.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recaloapp.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recaloapp.com/terms/
coverage:
  checked: '2026-11-22'
  detail: The provider's documentation site is heavily JavaScript‑rendered, preventing automated retrieval of machine‑readable specs.
  evidence:
  - status: 200
    url: https://recaloapp.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Recalo is a personal memory app that lets users save recipes, movies, books, places, and articles from anywhere. Using AI, it turns saved items into a structured, searchable library, enabling easy recall and organization. The service is free to use with optional Pro plans for increased AI content limits.
image: https://recaloapp.com/og.png
layout: provider
modified: '2026-11-22'
name: Recalo
nav: Providers
network: true
overview: 'Recalo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Memory, Productivity, Artificial Intelligence, Note Taking, and Lifestyle.


  Recalo''s developer surface includes getting-started guide, documentation, pricing, and 10 more developer resources.'
plans:
- name: Recalo Plans Pricing
  plan_count: 2
  slug: recaloapp-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
  name: Recalo Domain Security
  slug: recaloapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: recaloapp-com
tags:
- Personal Memory
- Productivity
- Artificial Intelligence
- Note Taking
- Lifestyle
website: https://recaloapp.com/
---
