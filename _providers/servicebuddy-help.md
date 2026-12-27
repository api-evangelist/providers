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
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation and guides for Service Buddy's AI‑powered auto‑repair platform.
  name: Service Buddy API
  slug: service-buddy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/servicebuddy-help/llms/servicebuddy-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servicebuddy-help-llms.txt
- group: other
  href: https://artifacts.apis.io/servicebuddy-help/a2a/servicebuddy-help-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/servicebuddy-help-a2a.yml
- group: other
  href: https://artifacts.apis.io/servicebuddy-help/hosts/servicebuddy-help-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servicebuddy-help-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.servicebuddy.help/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.servicebuddy.help/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.servicebuddy.help/guides
- group: auth
  href: https://artifacts.apis.io/servicebuddy-help/security/servicebuddy-help-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicebuddy-help-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servicebuddy.help/
coverage:
  checked: '2026-11-24'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.servicebuddy.help/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Service Buddy provides an AI‑powered platform that helps consumers find auto‑repair coupons, discounts, and fair pricing. Users can upload a mechanic’s quote and compare it against data from over 230,000 shops to uncover savings, spot overcharges, and get transparent repair cost estimates. The service also offers a searchable directory of local auto shops and tools for comparing prices.
image: https://www.servicebuddy.help/og-image.png
layout: provider
modified: '2026-11-24'
name: Service Buddy
nav: Providers
network: true
overview: 'Service Buddy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Auto Repair, Artificial Intelligence, Discounts, Pricing, and Consumer.


  Service Buddy''s developer surface includes documentation and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Service Buddy Domain Security
  slug: servicebuddy-help-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: servicebuddy-help
tags:
- Auto Repair
- Artificial Intelligence
- Discounts
- Pricing
- Consumer
website: https://servicebuddy.help/
---
