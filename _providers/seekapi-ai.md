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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SeekAPI Technology Limited Agentic Access
  operation_count: 3
  slug: seekapi-ai-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://seekapi.ai
  baseurl_source: declared
  description: The China Supply Check API from SeekAPI Technology Limited — 1 operation(s) for china supply check.
  name: SeekAPI Technology Limited China Supply Check API
  slug: seekapi-ai-china-supply-check-api
- baseURL: https://seekapi.ai
  baseurl_source: declared
  description: The For Agents API from SeekAPI Technology Limited — 1 operation(s) for for agents.
  name: SeekAPI Technology Limited For Agents API
  slug: seekapi-ai-for-agents-api
- baseURL: https://seekapi.ai
  baseurl_source: declared
  description: The .well Known API from SeekAPI Technology Limited — 1 operation(s) for .well known.
  name: SeekAPI Technology Limited .well Known API
  slug: seekapi-ai-well-known-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/seekapi-ai/agentic-access/seekapi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seekapi-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/seekapi-ai/rules/seekapi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/seekapi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/seekapi-ai/errors/seekapi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seekapi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seekapi-ai/conformance/seekapi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seekapi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seekapi-ai/llms/seekapi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seekapi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/seekapi-ai/mcp/seekapi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/seekapi-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/seekapi-ai/hosts/seekapi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seekapi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/seekapi-ai/vendors/seekapi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seekapi-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://seekapi.ai/trust
- group: auth
  href: https://artifacts.apis.io/seekapi-ai/security/seekapi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seekapi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seekapi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://seekapi.ai/about
- group: docs
  title: ''
  type: APIReference
  url: https://seekapi.ai/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://seekapi.ai/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://seekapi.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seekapi.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seekapi.ai/terms
created: '2026-11-23'
description: SeekAPI Technology Limited provides China-side procurement services for overseas buyers and AI agents. It offers live supplier quotations, sourcing guidance, and compliance logistics, enabling users to obtain verified Chinese supplier quotes, compare pricing, and manage procurement workflows through an AI‑assisted platform. The service includes a paid RFQ check, optional human‑review scopes, and integrates with payment providers for transaction handling.
layout: provider
mcp_servers:
- description: Remote MCP server at api.seekapi.ai.
  name: SeekAPI Technology Limited MCP Server
  slug: seekapi-ai-mcp-yml
modified: '2026-11-23'
name: SeekAPI Technology Limited
nav: Providers
network: true
overview: 'SeekAPI Technology Limited publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: China Supply Check API, For Agents API, and .well Known API. Tagged areas include Company, Procurement, China, Artificial Intelligence, and Supply Chain.


  The SeekAPI Technology Limited catalog on APIs.io includes 1 Spectral governance ruleset.


  SeekAPI Technology Limited''s developer surface includes documentation, API reference, getting-started guide, support, and 13 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: SeekAPI Technology Limited API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: seekapi-ai-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 36.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.8
    contract_governance: 18.2
    contract_quality: 46.2
    developer_ergonomics: 32.6
    discoverability: 71.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: SeekAPI Technology Limited Domain Security
  slug: seekapi-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: seekapi-ai
tags:
- Company
- Procurement
- China
- Artificial Intelligence
- Supply Chain
website: https://seekapi.ai/
---
