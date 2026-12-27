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
api_count: 1
apis:
- description: Reevol provides an AI‑powered Revenue OS API (details not publicly documented).
  name: Reevol API
  slug: reevol-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/reevol-com/llms/reevol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reevol-com-llms.txt
- group: other
  href: https://artifacts.apis.io/reevol-com/hosts/reevol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reevol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reevol-com/vendors/reevol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reevol-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reevol.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.reevol.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reevol.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.reevol.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/reevol-com/security/reevol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reevol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reevol.com/
coverage:
  checked: '2026-11-23'
  detail: OpenAPI spec endpoint https://api.reevol.com/openapi.json returns 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.reevol.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-22'
description: Reevol is an AI‑powered Revenue OS that unifies the global Customer‑to‑Cash journey for businesses worldwide. It automates KYB, payments, invoicing, reconciliation and cash‑application in a single platform, serving importers, exporters, wholesalers and distributors. Backed by Team8, Reevol aims to simplify cross‑border trade and accelerate growth for global trade players.
image: https://cdn.prod.website-files.com/69629770f54a10fcd0b6748a/699ef5f71228aff8b7dc2531_V-1%20(1).jpg
layout: provider
modified: '2026-11-22'
name: Reevol
nav: Providers
network: true
overview: 'Reevol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, B2B, Payments, Receivables, and Artificial Intelligence.


  Reevol''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 19.5
      score: 8.3
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reevol Domain Security
  slug: reevol-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reevol-com
tags:
- Fintech
- B2B
- Payments
- Receivables
- Artificial Intelligence
- Global Trade
website: https://reevol.com/
---
