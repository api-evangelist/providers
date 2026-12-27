---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/integrated-development-environment/rules/integrated-development-environment-rules.yml
  title: ''
  type: Rules
  url: rules/integrated-development-environment-rules.yml
- group: docs
  title: ''
  type: Reference
  url: https://en.wikipedia.org/wiki/Integrated_development_environment
- group: docs
  title: ''
  type: Reference
  url: https://microsoft.github.io/language-server-protocol/
- group: docs
  title: ''
  type: Reference
  url: https://modelcontextprotocol.io/
created: '2026-04-28'
description: Integrated Development Environment (IDE) is a software application that consolidates the core developer workflow into a single interface, typically combining a source code editor, build automation tools, debugger, version control integration, intelligent code completion, refactoring, and language server protocol (LSP) support. Modern IDEs increasingly integrate AI coding assistants, agentic tooling, remote development containers, and Model Context Protocol (MCP) clients to extend the surface area beyond local file editing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/integrated-development-environment.png
layout: provider
modified: '2026-04-28'
name: Integrated Development Environment
nav: Providers
network: true
overview: 'Integrated Development Environment is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Coding, Code Editor, Debugging, Developer Experience, and Developer Tools.


  The Integrated Development Environment catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 25
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Integrated Development Environment API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: integrated-development-environment-rules
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/integrated-development-environment/integrated-development-environment-2026-06-20T183426.png
slug: integrated-development-environment
tags:
- AI Coding
- Code Editor
- Debugging
- Developer Experience
- Developer Tools
- IDE
- Integrated Development Environment
- Language Server Protocol
- LSP
- Refactoring
- Workspace
---
