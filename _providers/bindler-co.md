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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Bindler Agentic Access
  operation_count: 9
  slug: bindler-co-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://bindler.co/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Ai Act Classify API from Bindler — 1 operation(s) for ai act classify.
  name: Bindler Ai Act Classify API
  slug: bindler-co-ai-act-classify-api
- baseURL: https://bindler.co/api/v1
  baseurl_source: declared
  description: The Cbam Cost API from Bindler — 1 operation(s) for cbam cost.
  name: Bindler Cbam Cost API
  slug: bindler-co-cbam-cost-api
- baseURL: https://bindler.co/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Uae Corporate Tax API from Bindler — 1 operation(s) for uae corporate tax.
  name: Bindler Uae Corporate Tax API
  slug: bindler-co-uae-corporate-tax-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/bindler-co/capabilities/bindler-co-capability-edges.yml
  title: Bindler Business Capability Map
  type: CapabilityMap
  url: capabilities/bindler-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bindler-co/agentic-access/bindler-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bindler-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bindler-co/rules/bindler-co-rules.yml
  title: ''
  type: Spectral
  url: rules/bindler-co-rules.yml
- group: design
  href: https://artifacts.apis.io/bindler-co/errors/bindler-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bindler-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bindler-co/conformance/bindler-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bindler-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bindler-co/llms/bindler-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bindler-co-llms.txt
- group: build
  href: https://artifacts.apis.io/bindler-co/mcp/bindler-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bindler-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bindler-co/mcp/bindler-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bindler-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/bindler-co/hosts/bindler-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bindler-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/bindler-co/vendors/bindler-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bindler-co-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://bindler.co/status/
- group: docs
  title: ''
  type: Documentation
  url: https://bindler.co/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://bindler.co/whats-new/
- group: auth
  href: https://artifacts.apis.io/bindler-co/authentication/bindler-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bindler-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bindler-co/security/bindler-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bindler-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bindler.co/
created: '2026-11-02'
description: Bindler provides Excel workbooks, decks and datasets covering regulations such as the EU AI Act, CSRD, CBAM, IFRS S2, UAE tax and e‑invoicing, plus startup and project finance models. These tools help small companies comply by offering live‑formula spreadsheets, fully sourced data, and fixed‑price services sold through Gumroad.
image: https://bindler.co/img/aiact-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at bindler.co.
  name: Bindler MCP Server
  slug: bindler-co-mcp-yml
modified: '2026-11-02'
name: Bindler
nav: Providers
network: true
overview: 'Bindler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Ai Act Classify API, Cbam Cost API, and Uae Corporate Tax API. Tagged areas include Company, Data, Finance, Regulations, and Tools.


  The Bindler catalog on APIs.io includes 1 Spectral governance ruleset.


  Bindler''s developer surface includes documentation, API reference, authentication, and 13 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Bindler API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: bindler-co-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 49.6
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bindler Authentication
  slug: bindler-co-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Bindler Domain Security
  slug: bindler-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bindler-co
tags:
- Company
- Data
- Finance
- Regulations
- Tools
website: https://bindler.co/
---
