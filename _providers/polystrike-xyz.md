---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: false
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: polystrike-xyz Agentic Access
  operation_count: 32
  slug: polystrike-xyz-agentic-access
  summary_line: 32 operations · 2 acting
api_count: 1
apis:
- description: The bulk API from polystrike-xyz — 4 operation(s) for bulk.
  name: polystrike-xyz Bulk API
  slug: polystrike-xyz-bulk-api
- description: The history API from polystrike-xyz — 4 operation(s) for history.
  name: polystrike-xyz History API
  slug: polystrike-xyz-history-api
- description: The metadata API from polystrike-xyz — 7 operation(s) for metadata.
  name: polystrike-xyz Metadata API
  slug: polystrike-xyz-metadata-api
- description: The performance API from polystrike-xyz — 2 operation(s) for performance.
  name: polystrike-xyz Performance API
  slug: polystrike-xyz-performance-api
- description: The portfolio API from polystrike-xyz — 2 operation(s) for portfolio.
  name: polystrike-xyz Portfolio API
  slug: polystrike-xyz-portfolio-api
- description: The predictions API from polystrike-xyz — 3 operation(s) for predictions.
  name: polystrike-xyz Predictions API
  slug: polystrike-xyz-predictions-api
- description: The signals API from polystrike-xyz — 3 operation(s) for signals.
  name: polystrike-xyz Signals API
  slug: polystrike-xyz-signals-api
- description: The system API from polystrike-xyz — 3 operation(s) for system.
  name: polystrike-xyz System API
  slug: polystrike-xyz-system-api
- description: The usage API from polystrike-xyz — 4 operation(s) for usage.
  name: polystrike-xyz Usage API
  slug: polystrike-xyz-usage-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/polystrike-xyz/capabilities/polystrike-xyz-capability-edges.yml
  title: polystrike-xyz Business Capability Map
  type: CapabilityMap
  url: capabilities/polystrike-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/agentic-access/polystrike-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polystrike-xyz-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/polystrike-xyz/rate-limits/polystrike-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polystrike-xyz-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/rules/polystrike-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/polystrike-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/json-ld/polystrike-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/polystrike-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/vocabulary/polystrike-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/polystrike-xyz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/data-model/polystrike-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/polystrike-xyz-data-model.yml
- group: auth
  href: https://artifacts.apis.io/polystrike-xyz/authentication/polystrike-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polystrike-xyz-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.polystrike.xyz
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/lifecycle/polystrike-xyz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polystrike-xyz-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/errors/polystrike-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polystrike-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polystrike-xyz/conformance/polystrike-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polystrike-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/llms/polystrike-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polystrike-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/polystrike-xyz/mcp/polystrike-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polystrike-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/polystrike-xyz/hosts/polystrike-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polystrike-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/polystrike-xyz/vendors/polystrike-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polystrike-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/polystrike-xyz/security/polystrike-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polystrike-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polystrike.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://polystrike.xyz/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://polystrike.xyz/SKILL.md
- group: start
  title: ''
  type: GettingStarted
  url: https://polystrike.xyz/docs/guides/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://polystrike.xyz/#pricing
created: '2026-10-31'
description: Polystrike provides oracle intelligence for Polymarket tweet markets, delivering real‑time tweet counts, Monte Carlo forecasts, and expected‑value based trading signals. The service measures a median 11.5 seconds from tweet to count, offers free tier access and paid data plans, and supplies an API‑first interface for AI agents and developers. It includes endpoints for live counts, predictions, signals, and bulk data, with clear pricing and documentation.
image: https://polystrike.xyz/og-image.png
json_schemas:
- name: FreeKeyRequest
  property_count: 2
  slug: polystrike-xyz-free-key-request
- name: WaitlistRequest
  property_count: 5
  slug: polystrike-xyz-waitlist-request
jsonld:
- class_count: 4
  name: Polystrike Xyz Context
  property_count: 9
  slug: polystrike-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at polystrike.xyz.
  name: polystrike-xyz MCP Server
  slug: polystrike-xyz-mcp-yml
modified: '2026-10-31'
name: polystrike-xyz
nav: Providers
network: true
overview: 'polystrike-xyz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Bulk API, History API, Metadata API, and 6 more. Tagged areas include Company, Finance, Data, Prediction-Market, and Cryptocurrency.


  The polystrike-xyz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  polystrike-xyz''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: polystrike-xyz Plans Pricing
  plan_count: 0
  slug: polystrike-xyz-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: polystrike-xyz Rate Limits
  slug: polystrike-xyz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: polystrike-xyz API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: polystrike-xyz-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.98
  coverage:
    artifact_dirs: 31
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 45.8
    discoverability: 66.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polystrike-xyz/polystrike-xyz-2026-11-03T141359.png
security:
- kind: authentication
  name: polystrike-xyz Authentication
  slug: polystrike-xyz-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: polystrike-xyz Domain Security
  slug: polystrike-xyz-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: metadata
  slug: polystrike-xyz-metadata
- name: portfolio
  slug: polystrike-xyz-portfolio
- name: predictions
  slug: polystrike-xyz-predictions
- name: signals
  slug: polystrike-xyz-signals
- name: usage
  slug: polystrike-xyz-usage
slug: polystrike-xyz
tags:
- Company
- Finance
- Data
- Prediction-Market
- Cryptocurrency
website: https://polystrike.xyz/
---
