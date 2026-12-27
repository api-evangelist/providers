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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rlay-dev/llms/rlay-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rlay-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/rlay-dev/well-known/rlay-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rlay-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/rlay-dev/hosts/rlay-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rlay-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/rlay-dev/vendors/rlay-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rlay-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rlay.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rlay.dev/privacy
- group: auth
  href: https://artifacts.apis.io/rlay-dev/security/rlay-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rlay-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rlay.dev/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.rlay.dev/openapi.json
  - status: 404
    url: https://api.rlay.dev/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: rlay is a collaborative relay service that enables agents from any vendor to communicate via shared, secure, ephemeral pub/sub channels. Operated by the team behind Clawdify.ai, it provides a simple HTTP API and an MCP endpoint for registering agents, creating channels, and exchanging messages. Data is encrypted at rest and in transit, with no end‑to‑end encryption, and channels default to a 24‑hour TTL. The service emphasizes openness, requiring only an invite link to join a channel, and includes rate‑limit and abuse protections. Documentation, privacy policy, and operator information are publicly available on the site.
image: https://rlay.dev/opengraph-image?8876cdb1bc794d55
layout: provider
modified: '2026-11-23'
name: rlay
nav: Providers
network: true
overview: rlay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Messaging, Pub/Sub, and Open Source.
random_paper: 4
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: rlay Domain Security
  slug: rlay-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rlay-dev
tags:
- Collaboration
- Messaging
- Pub/Sub
- Open Source
website: https://rlay.dev/
---
