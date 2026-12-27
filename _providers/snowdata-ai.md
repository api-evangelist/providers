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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Snowdata Agentic Access
  operation_count: 4
  slug: snowdata-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: Read-only public proxies to SnowSure intelligence and Answer Engine.
  name: Snowdata Public API Proxies
  slug: snowdata-public-api-proxies
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/snowdata-ai/agentic-access/snowdata-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snowdata-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/snowdata-ai/rules/snowdata-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/snowdata-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/snowdata-ai/conformance/snowdata-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snowdata-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snowdata-ai/llms/snowdata-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snowdata-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/snowdata-ai/mcp/snowdata-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/snowdata-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/snowdata-ai/well-known/snowdata-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snowdata-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/snowdata-ai/hosts/snowdata-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snowdata-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/snowdata-ai/vendors/snowdata-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snowdata-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.snowdata.ai/for-ai/trust
- group: auth
  href: https://artifacts.apis.io/snowdata-ai/security/snowdata-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snowdata-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.snowdata.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.snowdata.ai/for-developers
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.snowdata.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://www.snowdata.ai/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.snowdata.ai/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.snowdata.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.snowdata.ai/legal/privacy
created: '2026-11-24'
description: Snowdata is the Snow Intelligence Company, founded in 2025, providing verified resort snow data through machine learning models and satellite inputs. It offers free base data and MCP for developers, premium analytics for enterprises, and publishes the open‑source Snow Spec standard. Snowdata serves resorts, aggregators, and AI assistants, aiming to make accurate snow information widely accessible.
image: https://www.snowdata.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.snowdata.ai.
  name: Snowdata MCP Server
  slug: snowdata-ai-mcp-yml
modified: '2026-11-24'
name: Snowdata
nav: Providers
network: true
overview: 'Snowdata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Snowdata, Artificial Intelligence, Snow, Resorts, and Data.


  The Snowdata catalog on APIs.io includes 1 Spectral governance ruleset.


  Snowdata''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 13 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Snowdata API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: snowdata-ai-rules
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 19.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 26.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snowdata Domain Security
  slug: snowdata-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snowdata-ai
tags:
- Snowdata
- Artificial Intelligence
- Snow
- Resorts
- Data
website: https://www.snowdata.ai/
---
