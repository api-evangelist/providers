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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/trovest-io/plans/trovest-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trovest-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trovest-io/llms/trovest-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trovest-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/trovest-io/well-known/trovest-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trovest-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/trovest-io/hosts/trovest-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trovest-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/trovest-io/vendors/trovest-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trovest-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trovest.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trovest.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trovest.io/pricing
- group: auth
  href: https://artifacts.apis.io/trovest-io/security/trovest-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trovest-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trovest.io/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at api.trovest.io endpoints.
  evidence:
  - status: 404
    url: https://api.trovest.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Trovest provides an AI‑powered investment analysis platform that delivers weekly analyst‑led stock picks, evidence‑backed research reports, and a suite of tools for DIY investors. It scores US‑listed stocks across ten quantitative metrics, offers daily market videos, portfolio management features, and premium research reports, all accessible via free and paid plans.
layout: provider
modified: '2026-11-27'
name: Trovest
nav: Providers
network: true
overview: 'Trovest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Picks, Market Videos, AI Research, Portfolio Intelligence, and Financial Data.


  Trovest''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Trovest Plans Pricing
  plan_count: 3
  slug: trovest-io-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trovest Domain Security
  slug: trovest-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trovest-io
tags:
- Stock Picks
- Market Videos
- AI Research
- Portfolio Intelligence
- Financial Data
- Investment Tools
website: https://trovest.io/
---
