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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, CORS‑open API providing source‑backed hardware end‑of‑sale and end‑of‑service‑life dates.
  name: EOSL.ai Hardware Lifecycle API
  slug: eosl-ai-hardware-lifecycle-api
- baseURL: https://eosl.ai
  baseurl_source: declared
  description: 'Free, CORS-open, no authentication and no sign-up. Every record carries the vendor bulletin URL the date was read from. 3299 products, 17159 part numbers, 19 manufacturers. Data is regenerated weekly '
  name: EOSL.ai Hardware Lifecycle API API
  slug: eosl-ai-hardware-lifecycle-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/eosl-ai/rules/eosl-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/eosl-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/eosl-ai/conformance/eosl-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eosl-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/eosl-ai/errors/eosl-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eosl-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/eosl-ai/llms/eosl-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eosl-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/eosl-ai/mcp/eosl-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eosl-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eosl-ai/well-known/eosl-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eosl-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/eosl-ai/hosts/eosl-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eosl-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/eosl-ai/vendors/eosl-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eosl-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eosl.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eosl.ai/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://eosl.ai/guides/
- group: auth
  href: https://artifacts.apis.io/eosl-ai/security/eosl-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eosl-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eosl.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://eosl.ai/.well-known/agent-skills/index.json
created: '2026-11-06'
description: EOSL.ai provides a comprehensive, source‑backed database of end‑of‑sale and end‑of‑service‑life (EOSL) dates for enterprise datacenter and network hardware. Users can look up hardware models, part numbers, and vendor information to determine support timelines, warranty expirations, and replacement planning. The platform aggregates data from manufacturers, resellers, and public records to help IT managers, procurement teams, and service providers make informed decisions about hardware lifecycle management and avoid unexpected downtime.
image: https://eosl.ai/og/site.png
layout: provider
mcp_servers:
- description: Remote MCP server at eosl.ai.
  name: EOSL.ai MCP Server
  slug: eosl-ai-mcp-yml
modified: '2026-11-06'
name: EOSL.ai
nav: Providers
network: true
overview: 'EOSL.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Hardware Lifecycle API API, and 1 more. Tagged areas include Company, Hardware, Lifecycle, and Data.


  The EOSL.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  EOSL.ai''s developer surface includes documentation and 13 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: EOSL.ai API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: eosl-ai-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 44.7
    developer_ergonomics: 15.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: EOSL.ai Domain Security
  slug: eosl-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eosl-ai
tags:
- Company
- Hardware
- Lifecycle
- Data
website: https://eosl.ai/
---
