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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/openbsp-dev/mcp/openbsp-dev-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/openbsp-dev-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/openbsp-dev/hosts/openbsp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openbsp-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/openbsp-dev/vendors/openbsp-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openbsp-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openbsp-dev/security/openbsp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openbsp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openbsp.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openbsp.dev/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matiasbattocchia
- group: other
  href: https://artifacts.apis.io/openbsp-dev/privacy/openbsp-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openbsp-dev-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found at known API hosts.
  evidence:
  - status: network_error
    url: https://api.openbsp.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: OpenBSP provides an open-source alternative to Twilio for WhatsApp Business integration, connecting developers directly to Meta’s WhatsApp Cloud API with self‑hosted or hosted options, multi‑tenant support, role‑based access, and AI‑agent readiness via a built‑in MCP server. Built with TypeScript, Deno Edge Functions, and Postgres, it is released under the public domain Unlicense for unrestricted use.
layout: provider
modified: '2026-10-30'
name: openbsp-dev
nav: Providers
network: true
overview: openbsp-dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, WhatsApp, Messaging, and Artificial Intelligence.
random_paper: 3
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openbsp-dev/openbsp-dev-2026-11-03T140631.png
security:
- kind: domain-security
  name: openbsp-dev Domain Security
  slug: openbsp-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openbsp-dev
tags:
- Company
- Open Source
- WhatsApp
- Messaging
- Artificial Intelligence
website: https://openbsp.dev/
---
