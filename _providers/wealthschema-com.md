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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wealthschema-com/llms/wealthschema-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wealthschema-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wealthschema-com/mcp/wealthschema-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wealthschema-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/wealthschema-com/hosts/wealthschema-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wealthschema-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wealthschema-com/vendors/wealthschema-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wealthschema-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.wealthschema.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.wealthschema.com/docs
- group: auth
  href: https://artifacts.apis.io/wealthschema-com/security/wealthschema-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthschema-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wealthschema.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wealthschema.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wealthschema.com/terms
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.wealthschema.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WealthSchema provides an evidence layer for AI in wealth management, offering open benchmarks, synthetic data sets, rule sets, and decision‑synth evaluation tools. Their platform lets fintech and wealth‑tech developers access cited financial‑planning figures, synthetic households with zero PII, and decision‑episode answer keys, all traceable to regulatory sources. This enables compliance‑by‑design testing of AI agents in regulated wealth contexts, with transparent provenance and no real‑customer data.
image: https://www.wealthschema.com/opengraph-image?83cbe09ec6363410
layout: provider
mcp_servers:
- description: Remote MCP server at www.wealthschema.com.
  name: WealthSchema MCP Server
  slug: wealthschema-com-mcp-yml
modified: '2026-11-28'
name: WealthSchema
nav: Providers
network: true
overview: 'WealthSchema is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Planning, Synthetic Data, AI Benchmark, WealthTech, and Compliance.


  WealthSchema''s developer surface includes documentation and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WealthSchema Domain Security
  slug: wealthschema-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wealthschema-com
tags:
- Financial Planning
- Synthetic Data
- AI Benchmark
- WealthTech
- Compliance
website: https://www.wealthschema.com/
---
