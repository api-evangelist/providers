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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fetchgate Agentic Access
  operation_count: 21
  slug: fetchgate-dev-agentic-access
  summary_line: 21 operations · 2 acting
api_count: 1
apis:
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Buy API from Fetchgate — 8 operation(s) for buy.
  name: Fetchgate Buy API
  slug: fetchgate-dev-buy-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Download API from Fetchgate — 1 operation(s) for download.
  name: Fetchgate Download API
  slug: fetchgate-dev-download-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Llms.txt API from Fetchgate — 1 operation(s) for llms.txt.
  name: Fetchgate Llms.txt API
  slug: fetchgate-dev-llms-txt-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Mcp API from Fetchgate — 1 operation(s) for mcp.
  name: Fetchgate MCP API
  slug: fetchgate-dev-mcp-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Meta API from Fetchgate — 1 operation(s) for meta.
  name: Fetchgate Meta API
  slug: fetchgate-dev-meta-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Openapi.json API from Fetchgate — 1 operation(s) for openapi.json.
  name: Fetchgate Openapi.json API
  slug: fetchgate-dev-openapi-json-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Products API from Fetchgate — 1 operation(s) for products.
  name: Fetchgate Products API
  slug: fetchgate-dev-products-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Read API from Fetchgate — 1 operation(s) for read.
  name: Fetchgate Read API
  slug: fetchgate-dev-read-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Scan API from Fetchgate — 1 operation(s) for scan.
  name: Fetchgate Scan API
  slug: fetchgate-dev-scan-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The Token API from Fetchgate — 1 operation(s) for token.
  name: Fetchgate Token API
  slug: fetchgate-dev-token-api
- baseURL: https://fetchgate.dev
  baseurl_source: declared
  description: The X402 API from Fetchgate — 2 operation(s) for x402.
  name: Fetchgate X402 API
  slug: fetchgate-dev-x402-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/fetchgate-dev/capabilities/fetchgate-dev-capability-edges.yml
  title: Fetchgate Business Capability Map
  type: CapabilityMap
  url: capabilities/fetchgate-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fetchgate-dev/agentic-access/fetchgate-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fetchgate-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fetchgate-dev/rules/fetchgate-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/fetchgate-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/fetchgate-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fetchgate-dev/errors/fetchgate-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fetchgate-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fetchgate-dev/conformance/fetchgate-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetchgate-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetchgate-dev/llms/fetchgate-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetchgate-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/fetchgate-dev/well-known/fetchgate-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fetchgate-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/fetchgate-dev/hosts/fetchgate-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fetchgate-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetchgate-dev/vendors/fetchgate-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fetchgate-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fetchgate-dev/authentication/fetchgate-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fetchgate-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fetchgate-dev/security/fetchgate-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetchgate-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetchgate.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://fetchgate.dev/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://fetchgate.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://fetchgate.dev/#store
- group: operate
  title: ''
  type: Support
  url: https://fetchgate.dev/#contact
- group: company
  title: ''
  type: Blog
  url: https://fetchgate.dev/blog
created: '2026-11-07'
description: Fetchgate provides a digital‑goods store where AI agents can purchase items via simple HTTP GET calls or MCP. It offers a catalog of products, payment via USDC using x402, and a web‑content API that returns clean Markdown or structured metadata for any URL. No account is required, and the platform includes tools, reports, and open APIs for developers.
layout: provider
modified: '2026-11-07'
name: Fetchgate
nav: Providers
network: true
overview: 'Fetchgate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Buy API, Download API, Llms.txt API, and 8 more. Tagged areas include Digital Goods, Payments, AI Agents, and Marketplace.


  The Fetchgate catalog on APIs.io includes 1 Spectral governance ruleset.


  Fetchgate''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Fetchgate API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 6
  slug: fetchgate-dev-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 44.7
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fetchgate Authentication
  slug: fetchgate-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fetchgate Domain Security
  slug: fetchgate-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: get-meta
  slug: fetchgate-dev-getmeta
  url: https://artifacts.apis.io/fetchgate-dev/skills/fetchgate-dev-getmeta.md
slug: fetchgate-dev
tags:
- Digital Goods
- Payments
- AI Agents
- Marketplace
website: https://fetchgate.dev/
---
