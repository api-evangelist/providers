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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: MollyBox Agentic Access
  operation_count: 8
  slug: mollybox-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: The Admin API from MollyBox — 1 operation(s) for admin.
  name: MollyBox Admin API
  slug: mollybox-admin-api
- description: The Health API from MollyBox — 1 operation(s) for health.
  name: MollyBox Health API
  slug: mollybox-health-api
- description: The Me API from MollyBox — 1 operation(s) for me.
  name: MollyBox Me API
  slug: mollybox-me-api
- description: The Resources API from MollyBox — 4 operation(s) for resources.
  name: MollyBox Resources API
  slug: mollybox-resources-api
artifact_total: 14
collections:
- collection_type: open
  name: Arcflow Admin API
  slug: open-mollybox-admin-api
- collection_type: open
  name: Arcflow Admin Health API
  slug: open-mollybox-health-api
- collection_type: open
  name: Arcflow Admin Me API
  slug: open-mollybox-me-api
- collection_type: open
  name: Arcflow Admin Resources API
  slug: open-mollybox-resources-api
common:
- group: other
  href: https://artifacts.apis.io/mollybox/overlays/mollybox-arcflow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mollybox-arcflow-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mollybox/agentic-access/mollybox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mollybox-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.mollybox.cn/
- group: auth
  href: https://artifacts.apis.io/mollybox/authentication/mollybox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mollybox-authentication.yml
- group: design
  href: https://artifacts.apis.io/mollybox/conventions/mollybox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mollybox-conventions.yml
- group: design
  href: https://artifacts.apis.io/mollybox/errors/mollybox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mollybox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mollybox/data-model/mollybox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mollybox-data-model.yml
- group: design
  href: https://artifacts.apis.io/mollybox/conformance/mollybox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mollybox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mollybox/mcp/mollybox-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mollybox-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mollybox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mollybox/llms/mollybox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mollybox-llms.txt
- group: auth
  href: https://artifacts.apis.io/mollybox/security/mollybox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mollybox-domain-security.yml
created: '2026-07-17'
description: MollyBox was added to the API Evangelist network as a consumer-sector portfolio lead of DCM Ventures. The domain mollybox.cn currently serves a live "Arcflow API" (v0.1.0) — a single-user, self-hosted resource-capture service built on FastAPI/uvicorn. It captures URL resources (auto-classified as github, x, wechat, or web), enriches their metadata, and tracks each item through a learning workflow (inbox, next, doing, done, archived), plus health and identity checks. All operations except the public health endpoint require an HTTP Bearer token. This profile reflects the real API discovered at the domain during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mollybox.png
layout: provider
modified: '2026-07-20'
name: MollyBox
nav: Providers
network: true
overview: 'MollyBox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Admin API, Health API, Me API, and 1 more. Tagged areas include Company, Consumer, Bookmarking, Resource Capture, and Read-it-Later.


  The MollyBox catalog on APIs.io includes 1 Spectral governance ruleset.


  MollyBox''s developer surface includes authentication and 11 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: MollyBox API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: mollybox-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 54.6
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MollyBox Authentication
  slug: mollybox-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MollyBox Domain Security
  slug: mollybox-domain-security
  summary_line: no transport/DNS hardening detected
skill_count: 2
skills:
- name: Capture a URL resource
  slug: mollybox-capture-resource
  url: https://artifacts.apis.io/mollybox/skills/mollybox-capture-resource.md
- name: Triage and open resources
  slug: mollybox-triage-resources
  url: https://artifacts.apis.io/mollybox/skills/mollybox-triage-resources.md
slug: mollybox
tags:
- Company
- Consumer
- Bookmarking
- Resource Capture
- Read-it-Later
- FastAPI
- Self-Hosted
website: https://www.mollybox.cn/
---
