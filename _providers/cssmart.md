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
  href: https://artifacts.apis.io/cssmart/hosts/cssmart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cssmart-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cs-smart.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/cssmart/security/cssmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cssmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cs-smart.com
coverage:
  checked: '2026-10-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s site.
  evidence:
  - status: 200
    url: https://www.cs-smart.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: CS‑Smart is a consulting and analytics firm that helps organizations across sectors—including finance, energy, public‑sector, and telecommunications—make data‑driven decisions. Their services cover market intelligence, behavioral change, crisis management, and digital tracking, delivering strategic insights to improve performance and innovation. The company’s website (cs‑smart.com) provides detailed information about expertise, solutions, and contact options.
layout: provider
modified: '2026-10-11'
name: Cssmart
nav: Providers
network: true
overview: Cssmart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consulting, Analytics, Market Intelligence, and Strategy.
random_paper: 5
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 5.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cssmart/cssmart-2026-11-03T125724.png
security:
- kind: domain-security
  name: Cssmart Domain Security
  slug: cssmart-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cssmart
tags:
- Consulting
- Analytics
- Market Intelligence
- Strategy
website: https://www.cs-smart.com
---
