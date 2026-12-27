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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/falko/well-known/falko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/falko-well-known.yml
- group: other
  href: https://artifacts.apis.io/falko/hosts/falko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/falko-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.falko.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.falko.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.falko.com/news/
- group: auth
  href: https://artifacts.apis.io/falko/security/falko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://falko.com
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on api.falko.com.
  evidence:
  - status: 0
    url: https://api.falko.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Falko is an established aircraft leasing and asset management company focused on the regional commercial aircraft market. It provides financing, leasing, and management services for 70‑150 seat aircraft, supporting airlines and investors worldwide. The firm highlights its fleet, senior team, and recent portfolio activities through its website, offering transparency and investor materials.
image: https://www.falko.com/wp-content/uploads/2024/12/Falko-Ownership-Announcement_Social.jpg
layout: provider
modified: '2026-12-13'
name: Falko
nav: Providers
network: true
overview: Falko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aircraft Leasing, Asset Management, Finance, Aviation, and Regional Aircraft.
random_paper: 5
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Falko Domain Security
  slug: falko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: falko
tags:
- Aircraft Leasing
- Asset Management
- Finance
- Aviation
- Regional Aircraft
website: https://falko.com
---
