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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/auxos/security/auxos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auxos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.useauxos.com
- group: start
  title: ''
  type: Login
  url: https://www.useauxos.com/signin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/auxos
created: '2026-07-17'
description: Auxos is an AI-powered customer research platform that builds 1:1 AI clones of a company's real customers to simulate how they respond to business decisions before those decisions ship. The company recruits and interviews real people matching a client's ideal customer profile, then models each participant as an always-on AI avatar grounded in that interview data. Teams use the resulting synthetic audience to test surveys, messaging, ad creative, pricing, and product flows and retrieve population-scale quantitative results plus qualitative commentary in minutes rather than the weeks traditional market research takes. Auxos is a Y Combinator (Spring 2026) company founded by Ashton Daniel, Jerry Wu, and Kerry Lu, targeting marketing, product, and research teams. This profile is maintained by API Evangelist; as of enrichment Auxos publishes no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/auxos.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.useauxos.com over HTTP.
  name: Auxos MCP Server
  slug: auxos
modified: '2026-07-18'
name: Auxos
nav: Providers
network: true
overview: Auxos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Research, Customer Research, Artificial Intelligence, and Consumer Insights.
random_paper: 0
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.34
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auxos/auxos-2026-07-25T201859.png
security:
- kind: domain-security
  name: Auxos Domain Security
  slug: auxos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: auxos
tags:
- Company
- Market Research
- Customer Research
- Artificial Intelligence
- Consumer Insights
- Simulation
- Synthetic Data
- Y Combinator
website: https://www.useauxos.com
---
