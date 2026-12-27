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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ScanHood Agentic Access
  operation_count: 10
  slug: scanhood-xyz-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Bots API from ScanHood — 1 operation(s) for bots.
  name: ScanHood Bots API
  slug: scanhood-xyz-bots-api
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Bridge Quote API from ScanHood — 1 operation(s) for bridge quote.
  name: ScanHood Bridge Quote API
  slug: scanhood-xyz-bridge-quote-api
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Launch API from ScanHood — 1 operation(s) for launch.
  name: ScanHood Launch API
  slug: scanhood-xyz-launch-api
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Mcp API from ScanHood — 1 operation(s) for mcp.
  name: ScanHood MCP API
  slug: scanhood-xyz-mcp-api
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Ohlcv API from ScanHood — 1 operation(s) for ohlcv.
  name: ScanHood Ohlcv API
  slug: scanhood-xyz-ohlcv-api
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Quote API from ScanHood — 1 operation(s) for quote.
  name: ScanHood Quote API
  slug: scanhood-xyz-quote-api
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Scan API from ScanHood — 1 operation(s) for scan.
  name: ScanHood Scan API
  slug: scanhood-xyz-scan-api
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Search API from ScanHood — 1 operation(s) for search.
  name: ScanHood Search API
  slug: scanhood-xyz-search-api
- baseURL: https://scanhood.xyz
  baseurl_source: declared
  description: The Stockback API from ScanHood — 2 operation(s) for stockback.
  name: ScanHood Stockback API
  slug: scanhood-xyz-stockback-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/scanhood-xyz/capabilities/scanhood-xyz-capability-edges.yml
  title: ScanHood Business Capability Map
  type: CapabilityMap
  url: capabilities/scanhood-xyz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scanhood-xyz/agentic-access/scanhood-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scanhood-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scanhood-xyz/rules/scanhood-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/scanhood-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/scanhood-xyz/errors/scanhood-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scanhood-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scanhood-xyz/conformance/scanhood-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scanhood-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scanhood-xyz/llms/scanhood-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scanhood-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/scanhood-xyz/hosts/scanhood-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scanhood-xyz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/scanhood-xyz/security/scanhood-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scanhood-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scanhood.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://scanhood.xyz/docs/
- group: docs
  title: ''
  type: Guides
  url: https://scanhood.xyz/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scanhood/scanhood
created: '2026-11-23'
description: ScanHood provides on‑chain data and automated safety heuristics for the Robinhood Chain. It offers a live token screener, honeypot and rug detection, tokenized stock listings, and a locked‑liquidity launchpad. The service is informational only and not financial advice, aiming to reduce risk for users exploring new tokens on Robinhood Chain.
image: https://scanhood.xyz/assets/og.png
layout: provider
modified: '2026-11-23'
name: ScanHood
nav: Providers
network: true
overview: 'ScanHood publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Bots API, Bridge Quote API, Launch API, and 6 more. Tagged areas include Honeypot Checker, Rug Scanner, Token Screener, and Launchpad.


  The ScanHood catalog on APIs.io includes 1 Spectral governance ruleset.


  ScanHood''s developer surface includes documentation and 11 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ScanHood API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: scanhood-xyz-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.14
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 51.9
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ScanHood Domain Security
  slug: scanhood-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: scanhood-xyz-agent-skill
  slug: scanhood-xyz-skill
  url: https://artifacts.apis.io/scanhood-xyz/skills/scanhood-xyz-skill.md
slug: scanhood-xyz
tags:
- Honeypot Checker
- Rug Scanner
- Token Screener
- Launchpad
website: https://scanhood.xyz/
---
