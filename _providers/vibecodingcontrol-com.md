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
- group: design
  href: https://artifacts.apis.io/vibecodingcontrol-com/conformance/vibecodingcontrol-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibecodingcontrol-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vibecodingcontrol-com/well-known/vibecodingcontrol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vibecodingcontrol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vibecodingcontrol-com/hosts/vibecodingcontrol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vibecodingcontrol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vibecodingcontrol-com/vendors/vibecodingcontrol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vibecodingcontrol-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibecodingcontrol.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibecodingcontrol.com/privacy
- group: auth
  href: https://artifacts.apis.io/vibecodingcontrol-com/security/vibecodingcontrol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibecodingcontrol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibecodingcontrol.com/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite accessible HTML documentation.
  evidence:
  - status: 200
    url: https://vibecodingcontrol.com/how-it-works
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vibe Coding Control (VCC) is an AI‑powered coding project tracker that aggregates task, agent and release history from AI coding assistants such as Codex, Claude Code and Cursor. It provides a web dashboard and a connector for Windows, macOS and Linux, letting developers view and control AI‑generated code, approve releases, and manage project workflows across development, integration, deployment stages. The service is operated by Dmytro Cherevko in California, USA, and emphasizes privacy with detailed data handling policies.
image: https://vibecodingcontrol.com/static/brand/og-image-en-v1.png
layout: provider
modified: '2026-11-28'
name: Vibe Coding Control
nav: Providers
network: true
overview: Vibe Coding Control is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coding, Project Management, Tracker, and Developer Tools.
random_paper: 23
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vibe Coding Control Domain Security
  slug: vibecodingcontrol-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vibecodingcontrol-com
tags:
- Artificial Intelligence
- Coding
- Project Management
- Tracker
- Developer Tools
website: https://vibecodingcontrol.com/
---
