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
- group: company
  title: ''
  type: BlogRSS
  url: https://leaf.space/feed/
- group: other
  href: https://artifacts.apis.io/leaf-space/hosts/leaf-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leaf-space-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://leaf.space/team/
- group: auth
  href: https://artifacts.apis.io/leaf-space/security/leaf-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaf-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leaf.space/
- group: commercial
  title: ''
  type: Pricing
  url: https://leaf.space/price-calculator/
- group: operate
  title: ''
  type: Support
  url: https://leaf.space/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leaf.space/privacy-statement-eu/
- group: docs
  title: ''
  type: Documentation
  url: https://leaf.space/leaf-line/
- group: start
  title: ''
  type: SignUp
  url: https://leaf.space/login/
- group: other
  href: https://artifacts.apis.io/leaf-space/privacy/leaf-space-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leaf-space-privacy-policy.yml
coverage:
  checked: 2026-09-23
  detail: The developer portal at https://portal.leaf.space/ returns a SPA with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://portal.leaf.space/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-23'
description: Leaf Space simplifies satellite connectivity worldwide by offering a global network of ground stations, dedicated services like Leaf Line, Leaf Key, and Leaf Hosting, and innovative solutions such as TreeNet. The company provides end‑to‑end ground segment services, enabling real‑time communication, data downlink, and command & control for LEO satellites, reducing latency and increasing operational efficiency for space operators.
image: https://leaf.space/wp-content/uploads/2024/09/05.jpeg
layout: provider
modified: '2026-10-06'
name: Leaf Space
nav: Providers
network: true
overview: 'Leaf Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Satellite, Connectivity, Ground Station, and Space.


  Leaf Space''s developer surface includes pricing, support, documentation, signup flow, and 7 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 14.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leaf-space/leaf-space-2026-10-11T110352.png
security:
- kind: domain-security
  name: Leaf Space Domain Security
  slug: leaf-space-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: leaf-space
tags:
- Company
- Satellite
- Connectivity
- Ground Station
- Space
website: https://leaf.space/
---
