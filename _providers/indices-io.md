---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: indices-io Agentic Access
  operation_count: 26
  slug: indices-io-agentic-access
  summary_line: 26 operations · 13 acting
api_count: 1
apis:
- description: The Indices REST API providing AI agent data services.
  name: Indices API
  slug: indices-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/indices-io/conformance/indices-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indices-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indices-io/llms/indices-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indices-io-llms.txt
- group: other
  href: https://artifacts.apis.io/indices-io/hosts/indices-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indices-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/indices-io/vendors/indices-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indices-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/indices-io/packages/indices-io-packages.yml
  title: ''
  type: SDKs
  url: packages/indices-io-packages.yml
- group: build
  href: https://artifacts.apis.io/indices-io/packages/indices-io-packages.yml
  title: ''
  type: Packages
  url: packages/indices-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.indices.io/
- group: auth
  href: https://artifacts.apis.io/indices-io/security/indices-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indices-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indices.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indicesio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/indicesio/indices-cursor-plugin
created: '2026-10-30'
description: Indices is building the infrastructure that enables AI agents to act across the web in real time, securely and reliably. The team brings decades of experience in large‑scale distributed systems, security, and low‑latency engineering, having built battle‑hardened platforms for finance and cloud services. Their platform aims to provide usable, trustworthy data and tooling for AI agents, supporting use‑cases from data retrieval to autonomous actions on the internet.
json_schemas:
- name: CaptureSession
  property_count: 6
  slug: indices-io-capture-session
- name: Connector
  property_count: 9
  slug: indices-io-connector
- name: CreateRunRequest
  property_count: 7
  slug: indices-io-create-run-request
- name: CreateSecretRequest
  property_count: 6
  slug: indices-io-create-secret-request
- name: File
  property_count: 8
  slug: indices-io-file
- name: Run
  property_count: 13
  slug: indices-io-run
jsonld:
- class_count: 40
  name: Indices Io Context
  property_count: 72
  slug: indices-io-context
layout: provider
modified: '2026-10-30'
name: indices-io
nav: Providers
network: true
overview: 'indices-io is listed with 1 API on the [APIs.io](https://apis.io/) network: Indices API. Tagged areas include Company, Artificial Intelligence, Infrastructure, Real-Time, and Security.


  The indices-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: indices-io Plans Pricing
  plan_count: 0
  slug: indices-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: indices-io Rate Limits
  slug: indices-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: indices-io API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 3
  slug: indices-io-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.9
  coverage:
    artifact_dirs: 33
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 22.6
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/indices-io/indices-io-2026-11-03T133735.png
security:
- kind: authentication
  name: indices-io Authentication
  slug: indices-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: indices-io Domain Security
  slug: indices-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: capture-sessions
  slug: indices-io-capture-sessions
  url: https://artifacts.apis.io/indices-io/skills/indices-io-capture-sessions.md
- name: runs
  slug: indices-io-runs
  url: https://artifacts.apis.io/indices-io/skills/indices-io-runs.md
slug: indices-io
tags:
- Company
- Artificial Intelligence
- Infrastructure
- Real-Time
- Security
website: https://indices.io/
---
