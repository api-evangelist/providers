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
  href: https://artifacts.apis.io/wombo-gg/hosts/wombo-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wombo-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/wombo-gg/vendors/wombo-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wombo-gg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wombo-gg/security/wombo-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wombo-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wombo.gg
coverage:
  checked: '2026-10-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found at the provider's API hosts.
  evidence:
  - status: error
    url: https://api.wombo.gg/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-25'
description: Wombo, operating under the brand Dream by WOMBO, provides AI‑powered tools that generate images, videos, and other creative media from textual prompts. Leveraging deep learning models, the platform enables users to create artwork, animations, and personalized content without requiring artistic expertise. The service is offered via web and mobile applications and includes APIs for developers to integrate generative AI capabilities into their own products. Wombo is backed by 500‑global and positioned within the AI‑generated content market.
layout: provider
modified: '2026-10-25'
name: Wombo
nav: Providers
network: true
overview: Wombo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative Art, Media, and Platform.
random_paper: 39
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.39
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wombo Domain Security
  slug: wombo-gg-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: wombo-gg
tags:
- Company
- Artificial Intelligence
- Generative Art
- Media
- Platform
website: https://wombo.gg
---
