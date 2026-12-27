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
api_count: 1
apis:
- description: Innio provides power generation equipment and digital services; the developer portal is at the corporate site but no machine‑readable API contract was found.
  name: Innio API
  slug: innio-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/innio/security/innio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/innio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/innio/security/innio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://innio.com
coverage:
  checked: 2026-12-14
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was discovered despite probing known hosts and documentation pages.
  evidence:
  - status: 0
    url: https://api.innio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Innio provides power generation equipment and energy solutions worldwide, offering brands such as Jenbacher and Waukesha. The company focuses on digital, service, and equipment offerings, emphasizing sustainability, low water consumption, and reliable power for data centers and industrial applications. It serves a global market with a strong emphasis on innovation, compliance, and customer support, as reflected in its extensive product portfolio and corporate values.
layout: provider
modified: '2026-12-13'
name: Innio
nav: Providers
network: true
overview: Innio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Power Generation, Sustainability, and Industrial.
random_paper: 21
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 13.2
      score: 16.4
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Innio Domain Security
  slug: innio-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Innio Vulnerability Disclosure
  slug: innio-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: innio
tags:
- Company
- Energy
- Power Generation
- Sustainability
- Industrial
website: https://innio.com
---
