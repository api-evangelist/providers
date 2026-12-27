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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 9.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tutorping-ai/llms/tutorping-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tutorping-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/tutorping-ai/mcp/tutorping-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tutorping-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tutorping-ai/well-known/tutorping-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tutorping-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tutorping-ai/hosts/tutorping-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tutorping-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tutorping-ai/vendors/tutorping-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tutorping-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tutorping-ai/security/tutorping-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tutorping-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tutorping.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tutorping.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tutorping.ai/terms.html
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 404
    url: https://api.tutorping.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: 'tutorping-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://tutorping.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at tutorping.ai.
  name: TutorPing MCP Server
  slug: tutorping-ai-mcp-yml
modified: '2026-11-27'
name: TutorPing
nav: Providers
network: true
overview: TutorPing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Test Prep and Independent Tutors.
random_paper: 11
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TutorPing Domain Security
  slug: tutorping-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tutorping-ai
tags:
- Test Prep
- Independent Tutors
website: https://tutorping.ai/
---
