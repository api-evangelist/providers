---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GLPcompare Agentic Access
  operation_count: 3
  slug: glpcompare-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://glpcompare.co
  baseurl_source: declared
  description: The Medications API from GLPcompare — 1 operation(s) for medications.
  name: GLPcompare Medications API
  slug: glpcompare-medications-api
- baseURL: https://glpcompare.co
  baseurl_source: declared
  description: The Prices API from GLPcompare — 1 operation(s) for prices.
  name: GLPcompare Prices API
  slug: glpcompare-prices-api
- baseURL: https://glpcompare.co
  baseurl_source: declared
  description: The Sellers API from GLPcompare — 1 operation(s) for sellers.
  name: GLPcompare Sellers API
  slug: glpcompare-sellers-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/glpcompare/agentic-access/glpcompare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glpcompare-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/glpcompare/plans/glpcompare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glpcompare-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/glpcompare/rules/glpcompare-rules.yml
  title: ''
  type: Spectral
  url: rules/glpcompare-rules.yml
- group: agent
  href: https://artifacts.apis.io/glpcompare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/glpcompare/errors/glpcompare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glpcompare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glpcompare/conformance/glpcompare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glpcompare-conformance.yml
- group: build
  href: https://artifacts.apis.io/glpcompare/mcp/glpcompare-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/glpcompare-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/glpcompare/well-known/glpcompare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glpcompare-well-known.yml
- group: agent
  href: https://artifacts.apis.io/glpcompare/llms/glpcompare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glpcompare-llms.txt
- group: other
  href: https://artifacts.apis.io/glpcompare/hosts/glpcompare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glpcompare-hosts.yml
- group: other
  href: https://artifacts.apis.io/glpcompare/vendors/glpcompare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glpcompare-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glpcompare.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glpcompare.co/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://glpcompare.co/news
- group: company
  title: ''
  type: Blog
  url: https://glpcompare.co/blog
- group: auth
  href: https://artifacts.apis.io/glpcompare/security/glpcompare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glpcompare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glpcompare.co
- group: docs
  title: ''
  type: Documentation
  url: https://glpcompare.co/api/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://glpcompare.co/api/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://glpcompare.co/prices
- group: other
  title: ''
  type: Methodology
  url: https://glpcompare.co/methodology
- group: agent
  href: https://artifacts.apis.io/glpcompare/mcp/glpcompare-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glpcompare-mcp.yml
created: '2026-11-08'
description: GLPcompare provides a free, read‑only MCP (Machine‑Readable Clinical Pricing) server that streams cash prices, clinical evidence, and FDA shortage status for GLP‑1 medications. The platform aggregates data from multiple providers, cites sources, and updates regularly, enabling researchers, clinicians, and patients to compare drug pricing and availability without authentication. It also offers tools such as find_glp1_prices, find_seller_glp1_prices, and list_glp1_medications via a simple HTTP API.
image: https://glpcompare.co/opengraph-image
layout: provider
mcp_servers:
- description: GLPcompare runs a remote MCP server at https://glpcompare.co/api/mcp (Streamable HTTP, no authentication). initialize and tools/list were called anonymously on 2026-11-25 and both returned 200; the to
  name: GLPcompare MCP Server manifest
  slug: glpcompare
modified: '2026-11-08'
name: GLPcompare
nav: Providers
network: true
overview: 'GLPcompare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Medications API, Prices API, and Sellers API. Tagged areas include GLP-1, Pricing, Healthcare, and Free.


  The GLPcompare catalog on APIs.io includes 1 Spectral governance ruleset.


  GLPcompare''s developer surface includes engineering blog, documentation, API reference, getting-started guide, and 18 more developer resources.'
plans:
- name: GLPcompare Plans Pricing
  plan_count: 1
  slug: glpcompare-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: GLPcompare API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: glpcompare-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 12.1
      score: 10.2
      weight: 0.15
    base: 36.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.5
    catalog_earned_first_party: 8.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.3
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 37.4
    discoverability: 70.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: GLPcompare Domain Security
  slug: glpcompare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glpcompare
tags:
- GLP-1
- Pricing
- Healthcare
- Free
website: https://glpcompare.co
---
