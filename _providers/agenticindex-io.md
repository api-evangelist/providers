---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A free, read-only remote MCP server (Streamable HTTP, no sign-in) that lets AI assistants search, profile, compare and rank agentic AI vendors from the Agentic Index, list lanes and capabilities, find
  name: Agentic Index MCP Server
  slug: agentic-index-mcp-server
artifact_total: 5
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://agenticindex.io/pricing
- group: operate
  href: https://artifacts.apis.io/agenticindex-io/rate-limits/agenticindex-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agenticindex-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agenticindex-io/plans/agenticindex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agenticindex-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agenticindex-io/conventions/agenticindex-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agenticindex-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/agenticindex-io/conformance/agenticindex-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agenticindex-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agenticindex-io/llms/agenticindex-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agenticindex-io-llms.txt
- group: other
  href: https://artifacts.apis.io/agenticindex-io/hosts/agenticindex-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agenticindex-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/agenticindex-io/integrations/agenticindex-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agenticindex-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agenticindex-io/vendors/agenticindex-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agenticindex-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agenticindex-io/security/agenticindex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agenticindex-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agenticindex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agenticindex.io/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agenticindex.io/use-this-data
- group: operate
  title: ''
  type: Support
  url: https://agenticindex.io/methodology#contact
- group: company
  title: ''
  type: Blog
  url: https://agenticindex.io/brief
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@TheAgenticIndex
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://agenticindex.io/mcp
  - status: 200
    url: https://agenticindex.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Agentic Index is an independent research index of B2B agentic AI vendors based in Austin, Texas. It grades each vendor from public evidence on a fixed taxonomy of buyer-facing capabilities, researches vendor pricing, publishes mechanical category rankings, head-to-head comparisons and a weekly verified change log, and accepts no payment for placement. Its data is available free through a read-only remote MCP server and RSS feeds.
image: https://agenticindex.io/brand/agentic-index-mark-512.png
layout: provider
mcp_servers:
- description: ''
  name: Agentic Index MCP Server
  slug: mcp
modified: '2026-12-24'
name: Agentic Index
nav: Providers
network: true
overview: 'Agentic Index is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Research, and Rankings.


  Agentic Index''s developer surface includes pricing, documentation, support, engineering blog, YouTube channel, and 11 more developer resources.'
plans:
- name: Agentic Index Plans Pricing
  plan_count: 1
  slug: agenticindex-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Agentic Index Rate Limits
  slug: agenticindex-io-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 22.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Agentic Index Domain Security
  slug: agenticindex-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agenticindex-io
tags:
- Company
- AI Agents
- MCP
- Research
- Rankings
- Comparisons
- Vendor Intelligence
website: https://agenticindex.io/
---
