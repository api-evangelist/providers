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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hesper Atlas Agentic Access
  operation_count: 6
  slug: hesperatlas-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://hesperatlas.com
  baseurl_source: declared
  description: The pay-per-call API from Hesper Atlas — 6 operation(s) for pay-per-call.
  name: Hesper Atlas Pay Per Call API
  slug: hesperatlas-com-pay-per-call-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/hesperatlas-com/capabilities/hesperatlas-com-capability-edges.yml
  title: Hesper Atlas Business Capability Map
  type: CapabilityMap
  url: capabilities/hesperatlas-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hesperatlas-com/agentic-access/hesperatlas-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hesperatlas-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hesperatlas-com/rules/hesperatlas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hesperatlas-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hesperatlas-com/vocabulary/hesperatlas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hesperatlas-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://hesperatlas.com/privacy
- group: design
  href: https://artifacts.apis.io/hesperatlas-com/errors/hesperatlas-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hesperatlas-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hesperatlas-com/conformance/hesperatlas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hesperatlas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hesperatlas-com/llms/hesperatlas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hesperatlas-com-llms.txt
- group: build
  href: https://artifacts.apis.io/hesperatlas-com/mcp/hesperatlas-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hesperatlas-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hesperatlas-com/mcp/hesperatlas-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hesperatlas-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hesperatlas-com/well-known/hesperatlas-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hesperatlas-com-security.txt
- group: agent
  href: https://artifacts.apis.io/hesperatlas-com/well-known/hesperatlas-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hesperatlas-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hesperatlas-com/hosts/hesperatlas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hesperatlas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hesperatlas-com/vendors/hesperatlas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hesperatlas-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hesperatlas-com/security/hesperatlas-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hesperatlas-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hesperatlas-com/security/hesperatlas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hesperatlas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hesperatlas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://hesperatlas.com/mcp-docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hesperatlas.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hesperatlas.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://hesperatlas.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://hesperatlas.com/pricing
created: '2026-11-11'
description: Hesper Atlas provides AI‑assisted stock signals for AI and growth investors. It offers a single systematic buy, hold or sell signal per name across about 150 US AI and growth stocks, plus Bitcoin and gold. The service is educational, free‑tier with no card required, and signals are recomputed after every US close from end‑of‑day data. Historical replay shows 615 closed signals since 2022 with a 62.9% profit rate, aiming to help investors profit from the AI revolution with transparent evidence and methodology.
image: https://hesperatlas.com/og/home.jpg?v=1794222819
layout: provider
mcp_servers:
- description: Remote MCP server at hesperatlas.com requiring OAuth.
  name: Hesper Atlas MCP Server
  slug: hesperatlas-com-mcp-yml
modified: '2026-11-11'
name: Hesper Atlas
nav: Providers
network: true
overview: 'Hesper Atlas publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Pay Per Call API. Tagged areas include Company, Artificial Intelligence, Finance, Stock Signals, and Education.


  The Hesper Atlas catalog on APIs.io includes 1 Spectral governance ruleset.


  Hesper Atlas'' developer surface includes documentation, support, pricing, and 19 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Hesper Atlas API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: hesperatlas-com-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 18.4
      score: 27.8
      weight: 0.15
    base: 32.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.99
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 14.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.0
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
    regime: Education & Research
    regime_id: education
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hesperatlas-com/hesperatlas-com-2026-12-08T214454.png
security:
- kind: domain-security
  name: Hesper Atlas Domain Security
  slug: hesperatlas-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Hesper Atlas Vulnerability Disclosure
  slug: hesperatlas-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hesperatlas-com
tags:
- Company
- Artificial Intelligence
- Finance
- Stock Signals
- Education
website: https://hesperatlas.com/
---
