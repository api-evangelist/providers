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
  href: https://artifacts.apis.io/pideaky/hosts/pideaky-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pideaky-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pideaky/security/pideaky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pideaky-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pideaky.com/en/
coverage:
  checked: '2026-12-23'
  detail: Pideaky sells loans and WhatsApp/email collections automation to Mexican SMBs through a WordPress marketing site with only a demo-request form; pideaky.com refused connections on 2026-12-23 and its last archived pages (2025-11 and 2026-08) carry no API, SDK or developer link.
  evidence:
  - status: connection-refused
    url: https://pideaky.com/en/
  - status: connection-refused
    url: https://pideaky.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Pideaky (Y Combinator Summer 2021, Monterrey, Mexico), whose site brands its product as Pagaky, helps offline Latin American small and medium businesses manage and accelerate cash flow: it offers inventory-based loans and automated collections management, sending payment reminders over WhatsApp and email, offering customers cash payment options at retail networks, and reconciling payments into a portfolio view. It publishes no public API, SDK or developer documentation.'
layout: provider
modified: '2026-12-23'
name: Pideaky
nav: Providers
network: true
overview: Pideaky is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Collection, and Payments.
random_paper: 23
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 19.5
      score: 2.5
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.91
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pideaky Domain Security
  slug: pideaky-domain-security
  summary_line: DNSSEC
slug: pideaky
tags:
- Company
- Fintech
- Lending
- Collection
- Payments
- Small Business
- Mexico
- Latin America
website: https://pideaky.com/en/
---
