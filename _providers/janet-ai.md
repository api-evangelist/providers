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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.janet.ai
  baseurl_source: declared
  description: Janet AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: Janet AI API
  slug: janet-ai-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/janet-ai/rules/janet-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/janet-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/janet-ai/vocabulary/janet-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/janet-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/janet-ai/conformance/janet-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/janet-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/janet-ai/mcp/janet-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/janet-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/janet-ai/well-known/janet-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/janet-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/janet-ai/hosts/janet-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/janet-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/janet-ai/vendors/janet-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/janet-ai-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.janet.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.janet.ai/
- group: auth
  href: https://artifacts.apis.io/janet-ai/security/janet-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/janet-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://janet.ai
created: '2026-12-17'
description: 'Janet AI is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
layout: provider
mcp_servers:
- description: Remote MCP server at docs.janet.ai.
  name: Janet AI MCP Server
  slug: janet-ai-mcp-yml
modified: '2026-12-17'
name: Janet AI
nav: Providers
network: true
overview: 'Janet AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Janet AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Janet AI''s developer surface includes getting-started guide, documentation, and 9 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Janet AI API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: janet-ai-rules
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 20.9
    discoverability: 48.3
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Janet AI Domain Security
  slug: janet-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: janet-ai
tags:
- Company
website: https://janet.ai
---
