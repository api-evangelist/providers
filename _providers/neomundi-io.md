---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Measures AI executions submitted as prompt/response pairs and returns structured JSON observations with measurement coverage and provenance; can issue a signed interoperability contract for a measurem
  name: NeoMundi Runtime Measurement API
  slug: runtime-measurement-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/neomundi-io/authentication/neomundi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neomundi-io-authentication.yml
- group: other
  href: https://artifacts.apis.io/neomundi-io/hosts/neomundi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neomundi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/neomundi-io/vendors/neomundi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neomundi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/neomundi-io/packages/neomundi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/neomundi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/neomundi-io/packages/neomundi-io-packages.yml
  title: ''
  type: Packages
  url: packages/neomundi-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/neomundi-io/security/neomundi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neomundi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neomundi.io
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/neomundi-io/neomundi-runtime-measurement/blob/main/QUICKSTART.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neomundi-io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neomundi.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neomundi.io/legal/
- group: start
  title: ''
  type: SignUp
  url: https://controltower.neomundi.io/welcome
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/neomundi-io/neomundi-runtime-measurement
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://neomundi.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: 'NeoMundi measures AI executions at runtime. Its Runtime Measurement API takes a prompt/response pair an application already produced and returns a versioned, structured JSON observation: measured quality signals (stability, coherence, semantic risk, hallucination), measurement status, coverage and provenance, plus an advisory governance decision. A measurement can be turned into a signed, portable interoperability contract (Ed25519/JWS) that anyone can verify through a public endpoint without a key. Also offered: an SSE generation path, a Python SDK and a local MCP connector.'
json_schemas:
- name: NeoMundi Runtime Governance Contract
  property_count: 5
  slug: neomundi-io-rgc-contract
layout: provider
mcp_servers:
- description: ''
  name: NeoMundi Measurement MCP
  slug: neomundi-measurement-mcp
modified: '2026-12-18'
name: NeoMundi
nav: Providers
network: true
overview: 'NeoMundi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Observability, AI Governance, and LLM Evaluation.


  NeoMundi''s developer surface includes authentication, documentation, signup flow, and 10 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 0
  name: NeoMundi Rate Limits
  slug: neomundi-io-rate-limits
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 26.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.4
    catalog_earned_first_party: 0.0
    catalog_gap: 74.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 39.5
    discoverability: 61.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NeoMundi Authentication
  slug: neomundi-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NeoMundi Domain Security
  slug: neomundi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neomundi-io
tags:
- Company
- Artificial Intelligence
- AI Observability
- AI Governance
- LLM Evaluation
- Measurements
- Provenance
website: https://neomundi.io
---
