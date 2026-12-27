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
    auth_clarity: false
    cli: half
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP streaming HTTP endpoint providing access to ephemeris data and tools.
  name: Caelus MCP
  slug: caelus-mcp
- description: 'Caelus API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Caelus API
  slug: ephemengine-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/ephemengine-com/rules/ephemengine-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ephemengine-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ephemengine-com/vocabulary/ephemengine-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ephemengine-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/ephemengine-com/cli/ephemengine-com-cli.yml
  title: ''
  type: CLI
  url: cli/ephemengine-com-cli.yml
- group: design
  href: https://artifacts.apis.io/ephemengine-com/conformance/ephemengine-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ephemengine-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ephemengine-com/llms/ephemengine-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ephemengine-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ephemengine-com/mcp/ephemengine-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ephemengine-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ephemengine-com/hosts/ephemengine-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ephemengine-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ephemengine-com/vendors/ephemengine-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ephemengine-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ephemengine.com/privacy
- group: auth
  href: https://artifacts.apis.io/ephemengine-com/security/ephemengine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ephemengine-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ephemengine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ephemengine.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ephemengine.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.ephemengine.com/docs/api
- group: operate
  title: ''
  type: Changelog
  url: https://www.ephemengine.com/changelog
- group: other
  title: ''
  type: Playground
  url: https://www.ephemengine.com/playground
created: '2026-11-06'
description: Caelus is a clean‑room, MIT‑licensed TypeScript suite for validated astrology computation. It computes planetary positions, charts, events, hellenistic timing techniques, Vedic methods, and citable chart facts across browser, edge, Node, and MCP clients, without Swiss Ephemeris code, AGPL licensing, or ephemeris files. The project provides a rich API for developers to integrate precise astrological data into applications, with extensive documentation, a playground, and a growing set of MCP tools for AI clients.
image: https://www.ephemengine.com/opengraph-image?56ca3addee0d41b0
layout: provider
mcp_servers:
- description: Remote MCP server at www.ephemengine.com.
  name: Caelus MCP Server
  slug: ephemengine-com-mcp-yml
modified: '2026-11-06'
name: Caelus
nav: Providers
network: true
overview: 'Caelus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, TypeScript, Open Source, MIT, and MCP.


  The Caelus catalog on APIs.io includes 1 Spectral governance ruleset.


  Caelus'' developer surface includes CLI, documentation, getting-started guide, API reference, changelog, and 11 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Caelus API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: ephemengine-com-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 22.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 44.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Caelus Domain Security
  slug: ephemengine-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ephemengine-com
tags:
- Astrology
- TypeScript
- Open Source
- MIT
- MCP
website: https://www.ephemengine.com/
---
