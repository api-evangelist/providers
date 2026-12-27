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
- description: Developer portal providing access to Nanoport's device interaction and sensor data APIs.
  name: Nanoport Developer API
  slug: nanoport-developer-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nanoport/hosts/nanoport-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nanoport-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nanoport.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://nanoport.io/press/
- group: auth
  href: https://artifacts.apis.io/nanoport/security/nanoport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nanoport-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nanoport.io/
coverage:
  checked: '2026-12-23'
  detail: The developer portal page provides information but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://nanoport.io/developerprogram/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Nanoport Technology Inc is a mobile R&D lab based in Silicon Valley, focusing on innovative haptic and folding tablet technologies. The company develops cutting‑edge hardware prototypes and provides API‑driven services for device interaction, sensor data, and user experience customization. Nanoport aims to accelerate product development cycles for startups and enterprises by offering flexible integration and rapid testing environments.
image: https://nanoport.io/wp-content/uploads/photo-of-folding-tablet-in-hands-smallv2.png
layout: provider
modified: '2026-12-23'
name: Nanoport
nav: Providers
network: true
overview: Nanoport is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, R&D, Haptics, and Silicon Valley.
random_paper: 1
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nanoport Domain Security
  slug: nanoport-domain-security
  summary_line: TLSv1.3
slug: nanoport
tags:
- Company
- Mobile
- R&D
- Haptics
- Silicon Valley
website: https://nanoport.io/
---
