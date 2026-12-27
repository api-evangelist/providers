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
  href: https://artifacts.apis.io/telestratum/hosts/telestratum-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telestratum-hosts.yml
- group: company
  title: ''
  type: Blog
  url: http://telestratum.com/blog
- group: auth
  href: https://artifacts.apis.io/telestratum/security/telestratum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telestratum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telestratum.com
coverage:
  checked: '2026-12-22'
  detail: The provider website offers no accessible OpenAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://telestratum.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Telestratum Networks Pvt Ltd provides advanced network solutions, focusing on smart network management and video portfolio services. Based in Bangalore, India, with a US office in Newark, DE, the company serves telecom operators like Vodacom, offering innovative services to differentiate in competitive markets. Their offerings include network optimization, traffic management, and consulting for enterprise clients.
layout: provider
modified: '2026-12-22'
name: Telestratum
nav: Providers
network: true
overview: 'Telestratum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Network Services, AI Native Networks, and Network Analytics.


  Telestratum''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Telestratum Domain Security
  slug: telestratum-domain-security
  summary_line: TLSv1.3
slug: telestratum
tags:
- Network Services
- AI Native Networks
- Network Analytics
website: https://www.telestratum.com
---
