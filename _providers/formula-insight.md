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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for converting Excel files into structured JSON with labels, currently in beta and requires an API key via a request form.
  name: Formula Insight API
  slug: formula-insight-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/formula-insight/vendors/formula-insight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formula-insight-vendors.yml
- group: agent
  href: https://artifacts.apis.io/formula-insight/llms/formula-insight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formula-insight-llms.txt
- group: other
  href: https://artifacts.apis.io/formula-insight/a2a/formula-insight-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/formula-insight-a2a.yml
- group: agent
  href: https://artifacts.apis.io/formula-insight/well-known/formula-insight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formula-insight-well-known.yml
- group: other
  href: https://artifacts.apis.io/formula-insight/hosts/formula-insight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formula-insight-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.formulainsight.io/api-reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formulainsight.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formulainsight
- group: auth
  href: https://artifacts.apis.io/formula-insight/security/formula-insight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formula-insight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.formulainsight.io/
coverage:
  checked: '2026-12-16'
  detail: Documentation provides only a request form for an API key and no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://docs.formulainsight.io/api-reference/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Formula Insight provides a platform that enables hedge funds and investment professionals to manage, query, and analyze financial models, SEC filings, estimates, and earnings transcripts quickly. Their service expedites investment research by delivering insights from complex financial data in minutes, helping users gain an edge in public markets. Backed by Y Combinator, the company focuses on accelerating decision‑making for asset managers through advanced analytics and model interrogation.
layout: provider
modified: '2026-12-16'
name: Formula Insight
nav: Providers
network: true
overview: 'Formula Insight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Analytics, Hedge Funds, and Data.


  Formula Insight''s developer surface includes API reference, documentation, and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 15.1
      score: 4.2
      weight: 0.15
    base: 9.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Formula Insight Domain Security
  slug: formula-insight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: formula-insight
tags:
- Company
- Finance
- Analytics
- Hedge Funds
- Data
website: https://www.formulainsight.io/
---
