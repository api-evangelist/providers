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
    agent_skills: documented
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
    operation_distinctiveness: distinct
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
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://fiskmas.dev
  baseurl_source: declared
  description: 'Fiskmås API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Fiskmås API
  slug: fiskmas-dev-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/fiskmas-dev/rules/fiskmas-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/fiskmas-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/fiskmas-dev/json-ld/fiskmas-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fiskmas-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/fiskmas-dev/vocabulary/fiskmas-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fiskmas-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fiskmas-dev/data-model/fiskmas-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fiskmas-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/fiskmas-dev/conformance/fiskmas-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fiskmas-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fiskmas-dev/llms/fiskmas-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiskmas-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/fiskmas-dev/hosts/fiskmas-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiskmas-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fiskmas-dev/security/fiskmas-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiskmas-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiskmas.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://fiskmas.dev/docs
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fiskmas.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://fiskmas.dev/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://fiskmas.dev/skill.md
coverage:
  checked: '2026-11-08'
  detail: Docs page is HTML rendered with JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://fiskmas.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Fiskmås is hosting for AI agents. It provides a platform where developers can add the MCP service, paste prompts into their harnesses, and approve accounts via email. The service aims to simplify AI agent deployment and management, offering documentation, status monitoring, pricing plans, and integration guides.
image: https://fiskmas.dev/og-1200x630.png
json_schemas:
- name: PostApiRegisterRequest
  property_count: 1
  slug: fiskmas-dev-post-api-register-request
jsonld:
- class_count: 1
  name: Fiskmas Dev Context
  property_count: 1
  slug: fiskmas-dev-context
layout: provider
modified: '2026-11-08'
name: Fiskmås
nav: Providers
network: true
overview: 'Fiskmås is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Hosting, Platform, MCP, and Agents.


  The Fiskmås catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fiskmås'' developer surface includes documentation, pricing, getting-started guide, and 10 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Fiskmås API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: fiskmas-dev-rules
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    base: 21.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fiskmås Domain Security
  slug: fiskmas-dev-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: fiskmas-dev-skill
  slug: fiskmas-dev-skill
  url: https://artifacts.apis.io/fiskmas-dev/skills/fiskmas-dev-skill.md
slug: fiskmas-dev
tags:
- Artificial Intelligence
- Hosting
- Platform
- MCP
- Agents
website: https://fiskmas.dev/
---
