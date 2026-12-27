---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: A static analysis tool for shell scripts that provides API access for linting and validation.
  name: ShellCheck API
  slug: shellcheck-api
- description: A collection of shell script utilities and code snippets accessible via API.
  name: Bash Snippets API
  slug: bash-snippets-api
- description: API for parsing and explaining shell commands in natural language.
  name: ExplainShell API
  slug: explainshell-api
- description: API for compiling and optimizing shell scripts.
  name: Shell Script Compiler API
  slug: shell-script-compiler-api
- description: API for correcting and hardening shell scripts for better reliability.
  name: Shellharden API
  slug: shellharden-api
artifact_total: 8
created: 2024-01-15 00:00:00+00:00
description: A collection of APIs and resources for Shell Scripting development, including utilities, documentation, and tools.
finops:
- has_sources: false
  method: generated
  name: Shell Scripting Finops
  primary_unit: request
  service_category: API
  slug: shell-scripting-finops
  template: true
image: https://example.com/shell-scripting-logo.png
layout: provider
modified: '2024-01-15'
name: Shell Scripting
nav: Providers
network: true
overview: Shell Scripting is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including ShellCheck API, Shell Script Compiler API, and 3 more. Tagged areas include Automation, Bash, CLI, DevOps, and Linux.
plans:
- name: Shell Scripting Plans Pricing
  plan_count: 3
  slug: shell-scripting-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Shell Scripting Rate Limits
  slug: shell-scripting-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 5
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 11.9
  previous_composite: 14.0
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
screenshot: https://apis.io/screenshots/shell-scripting/shell-scripting-2026-06-20T193800.png
slug: shell-scripting
tags:
- Automation
- Bash
- CLI
- DevOps
- Linux
- Scripting
- Shell
- Unix
website: https://example.com/apis.yaml
---
