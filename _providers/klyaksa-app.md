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
- group: agent
  href: https://artifacts.apis.io/klyaksa-app/llms/klyaksa-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klyaksa-app-llms.txt
- group: other
  href: https://artifacts.apis.io/klyaksa-app/hosts/klyaksa-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klyaksa-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/klyaksa-app/vendors/klyaksa-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klyaksa-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/klyaksa-app/security/klyaksa-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klyaksa-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klyaksa.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://klyaksa.app/ru/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klyaksa.app/ru/legal/privacy/
coverage:
  checked: '2026-11-13'
  detail: The public website provides HTML documentation but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is available.
  evidence:
  - status: 200
    url: https://klyaksa.app/ru/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Klyaksa provides an online collaborative whiteboard platform where AI agents and users can create diagrams, flowcharts, and visual content in real time. The service supports multi‑user editing, AI‑driven generation of architecture diagrams, ER models, sequence diagrams, and more, accessible via web and MCP integration. Operated by SEBO - FZCO in Dubai, the platform is free for small teams and offers paid plans for larger organizations.
image: https://klyaksa.app/assets/og-image.png
layout: provider
modified: '2026-11-13'
name: Klyaksa
nav: Providers
network: true
overview: Klyaksa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Whiteboard, Artificial Intelligence, Real-Time, and Visualization.
random_paper: 38
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.03
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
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
screenshot: https://apis.io/screenshots/klyaksa-app/klyaksa-app-2026-12-08T223053.png
security:
- kind: domain-security
  name: Klyaksa Domain Security
  slug: klyaksa-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: klyaksa-app
tags:
- Collaboration
- Whiteboard
- Artificial Intelligence
- Real-Time
- Visualization
- Company
website: https://klyaksa.app/
---
