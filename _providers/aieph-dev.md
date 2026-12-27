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
- description: AIeph provides AI services; no public machine‑readable API contract was found.
  name: AIeph API
  slug: aieph-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/aieph-dev/hosts/aieph-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aieph-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/aieph-dev/vendors/aieph-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aieph-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aieph.dev/privacy
- group: auth
  href: https://artifacts.apis.io/aieph-dev/security/aieph-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aieph-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aieph.dev/
- group: other
  href: https://artifacts.apis.io/aieph-dev/privacy/aieph-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aieph-dev-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: 'The provider''s site aieph.dev is open but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec could be discovered despite probing known endpoints and the MCP tools/list endpoint returned a 406. '
  evidence:
  - status: 406
    url: https://aieph.dev/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: 'aieph-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://aieph.dev/favicon.png
layout: provider
modified: '2026-11-01'
name: AIeph
nav: Providers
network: true
overview: AIeph is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include knowledge cache, AI Coding Agents, Privacy, and shared cache.
random_paper: 3
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 6.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aieph-dev/aieph-dev-2026-12-08T092127.png
security:
- kind: domain-security
  name: AIeph Domain Security
  slug: aieph-dev-domain-security
  summary_line: TLSv1.3
slug: aieph-dev
tags:
- knowledge cache
- AI Coding Agents
- Privacy
- shared cache
website: https://aieph.dev/
---
