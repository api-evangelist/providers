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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Standout platform offers an MCP JSON-RPC endpoint at /api/mcp, but no public OpenAPI or other machine‑readable contract is published.
  name: Standout MCP API
  slug: standout-mcp-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/standoutmcp-io/changelog/standoutmcp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/standoutmcp-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/standoutmcp-io/llms/standoutmcp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/standoutmcp-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/standoutmcp-io/well-known/standoutmcp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/standoutmcp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/standoutmcp-io/hosts/standoutmcp-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/standoutmcp-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/standoutmcp-io/vendors/standoutmcp-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/standoutmcp-io-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://standoutmcp.io/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://standoutmcp.io/changelog
- group: auth
  href: https://artifacts.apis.io/standoutmcp-io/security/standoutmcp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standoutmcp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://standoutmcp.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://standoutmcp.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://standoutmcp.io/terms
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only an MCP JSON‑RPC endpoint exists.
  evidence:
  - status: 405
    url: https://standoutmcp.io/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Standout provides AI‑built client website auditing and improvement services. It scans public webpages, scores design quality across 70 checks, and generates actionable fixes for coding agents such as Claude, Cursor, or Codex. Users can run a free trial scan and then subscribe for $19/month for up to 2,000 calls, commercial layers, and monitoring. The platform aims to make AI‑generated sites client‑ready with before‑and‑after proof galleries.
image: https://standoutmcp.io/brand/standout-og-receipts.jpg
layout: provider
modified: '2026-11-25'
name: Standout
nav: Providers
network: true
overview: 'Standout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Web Design, Auditing, Automation, and Software-as-a-Service.


  Standout''s developer surface includes changelog, documentation, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Standout Domain Security
  slug: standoutmcp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: standoutmcp-io
tags:
- Artificial Intelligence
- Web Design
- Auditing
- Automation
- Software-as-a-Service
- Client Sites
website: https://standoutmcp.io/
---
