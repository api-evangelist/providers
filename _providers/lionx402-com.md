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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lion X402 Agentic Access
  operation_count: 4
  slug: lionx402-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://lionx402.com
  baseurl_source: declared
  description: 'Primary agent offers: OFAC wallet $0.001, multi-sanctions $0.02, company research $0.03, org enrich $0.04, compliance $0.05, verified company file $0.95'
  name: Lion X402 Heroes API
  slug: lionx402-com-heroes-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/lionx402-com/capabilities/lionx402-com-capability-edges.yml
  title: Lion X402 Business Capability Map
  type: CapabilityMap
  url: capabilities/lionx402-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lionx402-com/agentic-access/lionx402-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lionx402-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lionx402-com/rules/lionx402-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lionx402-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lionx402-com/vocabulary/lionx402-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lionx402-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lionx402-com/errors/lionx402-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lionx402-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lionx402-com/conformance/lionx402-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lionx402-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lionx402-com/llms/lionx402-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lionx402-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lionx402-com/mcp/lionx402-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lionx402-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/lionx402-com/hosts/lionx402-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lionx402-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lionx402-com/vendors/lionx402-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lionx402-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lionx402-com/security/lionx402-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lionx402-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lionx402.com/
created: '2026-11-17'
description: Lion X402 provides a suite of paid, on‑demand compliance and enrichment APIs for blockchain addresses and companies. Its LION platform offers OFAC wallet screening, counter‑party rechecks, multi‑list sanctions bundles, company research, firmographic enrichment, and token verdicts, all priced per call in USDC. The service runs on the Base network (eip155:8453) and integrates with Coinbase’s CDP facilitator. Documentation, pricing, and a developer console are publicly available at lionx402.com.
layout: provider
mcp_servers:
- description: Remote MCP server at lionx402.com.
  name: Lion X402 MCP Server
  slug: lionx402-com-mcp-yml
modified: '2026-11-17'
name: Lion X402
nav: Providers
network: true
overview: 'Lion X402 publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Heroes API. Tagged areas include Blockchain, Compliance, Data Enrichment, and Payments.


  The Lion X402 catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Lion X402 API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: lionx402-com-rules
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 19.5
      score: 4.2
      weight: 0.15
    base: 22.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 52.7
    developer_ergonomics: 0.0
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lionx402-com/lionx402-com-2026-12-08T224859.png
security:
- kind: domain-security
  name: Lion X402 Domain Security
  slug: lionx402-com-domain-security
  summary_line: TLSv1.3
slug: lionx402-com
tags:
- Blockchain
- Compliance
- Data Enrichment
- Payments
website: https://lionx402.com/
---
