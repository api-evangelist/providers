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
- description: Zebedee provides a platform for secure data exchange and integration services.
  name: Zebedee API
  slug: zebedee-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/zebedee/hosts/zebedee-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zebedee-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://www.zebedee.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zebedee.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/zebedee/security/zebedee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zebedee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zebedee.com
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on api.zebedee.com.
  evidence:
  - status: 0
    url: https://api.zebedee.com/openapi.json
  - status: 0
    url: https://api.zebedee.com/openapi.yaml
  - status: 0
    url: https://api.zebedee.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Zebedee is a technology company offering a platform for secure data exchange and integration services. The company focuses on providing APIs that enable businesses to connect disparate systems, automate workflows, and manage data securely across cloud and on‑premise environments. Zebedee emphasizes compliance, scalability, and developer-friendly documentation, aiming to simplify complex integration challenges for enterprises and developers alike.
layout: provider
modified: '2026-12-25'
name: Zebedee
nav: Providers
network: true
overview: 'Zebedee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laboratory, Instruments, Manufacturing, and Data Exchange.


  Zebedee''s developer surface includes support and 4 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  name: Zebedee Domain Security
  slug: zebedee-domain-security
  summary_line: TLSv1.3
slug: zebedee
tags:
- Company
- Laboratory
- Instruments
- Manufacturing
- Data Exchange
website: https://www.zebedee.com
---
