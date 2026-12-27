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
- description: Multilingual address translation service API.
  name: WIA Address API
  slug: wia-address-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wiaaddress-com/llms/wiaaddress-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wiaaddress-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wiaaddress-com/hosts/wiaaddress-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wiaaddress-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wiaaddress-com/security/wiaaddress-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiaaddress-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wiaaddress.com/
coverage:
  checked: '2026-11-29'
  detail: Provider website offers API docs but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 0
    url: https://api.wiaaddress.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WIA Address provides a multilingual address translation service, converting addresses between Korean, English, Japanese, Chinese and 200+ other languages. The platform offers AI‑powered address conversion, a unique WIA Pin Code system for global location identification, and supports e‑commerce, travel and logistics use‑cases. It aims to simplify international shipping and location sharing with accurate, language‑agnostic address data.
image: https://www.thekorean.today/wp-content/uploads/og-family/wiaaddress.com.png
layout: provider
modified: '2026-11-28'
name: WIA Address
nav: Providers
network: true
overview: WIA Address is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Address, Translation, Multilingual, Artificial Intelligence, and Logistics.
random_paper: 27
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WIA Address Domain Security
  slug: wiaaddress-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wiaaddress-com
tags:
- Address
- Translation
- Multilingual
- Artificial Intelligence
- Logistics
website: https://wiaaddress.com/
---
