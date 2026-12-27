---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ScholarMuse Agentic Access
  operation_count: 32
  slug: scholarmuse-ai-agentic-access
  summary_line: 32 operations · 5 acting
api_count: 1
apis:
- baseURL: https://scholarmuse.ai
  baseurl_source: declared
  description: The astro API from ScholarMuse — 3 operation(s) for astro.
  name: ScholarMuse Astro API
  slug: scholarmuse-ai-astro-api
- baseURL: https://scholarmuse.ai
  baseurl_source: declared
  description: The chem API from ScholarMuse — 2 operation(s) for chem.
  name: ScholarMuse Chem API
  slug: scholarmuse-ai-chem-api
- baseURL: https://scholarmuse.ai
  baseurl_source: declared
  description: The earth API from ScholarMuse — 5 operation(s) for earth.
  name: ScholarMuse Earth API
  slug: scholarmuse-ai-earth-api
- baseURL: https://scholarmuse.ai
  baseurl_source: declared
  description: The general API from ScholarMuse — 15 operation(s) for general.
  name: ScholarMuse General API
  slug: scholarmuse-ai-general-api
- baseURL: https://scholarmuse.ai
  baseurl_source: declared
  description: The humanities API from ScholarMuse — 2 operation(s) for humanities.
  name: ScholarMuse Humanities API
  slug: scholarmuse-ai-humanities-api
- baseURL: https://scholarmuse.ai
  baseurl_source: declared
  description: The life API from ScholarMuse — 5 operation(s) for life.
  name: ScholarMuse Life API
  slug: scholarmuse-ai-life-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/scholarmuse-ai/capabilities/scholarmuse-ai-capability-edges.yml
  title: ScholarMuse Business Capability Map
  type: CapabilityMap
  url: capabilities/scholarmuse-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scholarmuse-ai/agentic-access/scholarmuse-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scholarmuse-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scholarmuse-ai/plans/scholarmuse-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scholarmuse-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scholarmuse-ai/rules/scholarmuse-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/scholarmuse-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/scholarmuse-ai/json-ld/scholarmuse-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scholarmuse-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/scholarmuse-ai/vocabulary/scholarmuse-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scholarmuse-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scholarmuse-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scholarmuse-ai/data-model/scholarmuse-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scholarmuse-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/scholarmuse-ai/cli/scholarmuse-ai-cli.yml
  title: ''
  type: CLI
  url: cli/scholarmuse-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/scholarmuse-ai/errors/scholarmuse-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scholarmuse-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scholarmuse-ai/conformance/scholarmuse-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scholarmuse-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scholarmuse-ai/llms/scholarmuse-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scholarmuse-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/scholarmuse-ai/well-known/scholarmuse-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scholarmuse-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/scholarmuse-ai/hosts/scholarmuse-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scholarmuse-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/scholarmuse-ai/vendors/scholarmuse-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scholarmuse-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scholarmuse-ai/authentication/scholarmuse-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scholarmuse-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scholarmuse-ai/security/scholarmuse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scholarmuse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scholarmuse.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scholarmuse.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://scholarmuse.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://scholarmuse.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://scholarmuse.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://scholarmuse.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scholarmuse.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://scholarmuse.ai/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scholarmuse.ai/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://scholarmuse.ai/changelog
created: '2026-11-23'
description: ScholarMuse provides an Academic MCP server offering research tools for AI agents, enabling citation checking, reference verification, data lookup across 50+ official sources, and generation of scientific figures. The platform supports connections with Claude, ChatGPT, Codex, and Cursor, offering free daily tools and a pricing tier for extended usage. It aims to facilitate academic research integration for AI applications.
image: https://scholarmuse.ai/images/og-default.png
json_schemas:
- name: ToolResult
  property_count: 9
  slug: scholarmuse-ai-tool-result
jsonld:
- class_count: 3
  name: Scholarmuse Ai Context
  property_count: 25
  slug: scholarmuse-ai-context
layout: provider
modified: '2026-11-23'
name: ScholarMuse
nav: Providers
network: true
overview: 'ScholarMuse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Astro API, Chem API, Earth API, and 3 more. Tagged areas include Academic, Artificial Intelligence, Research, Tools, and Citations.


  The ScholarMuse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScholarMuse''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, changelog, and 20 more developer resources.'
plans:
- name: ScholarMuse Plans Pricing
  plan_count: 4
  slug: scholarmuse-ai-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: ScholarMuse API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: scholarmuse-ai-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 18.4
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScholarMuse Authentication
  slug: scholarmuse-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ScholarMuse Domain Security
  slug: scholarmuse-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: scholarmuse-ai-get-comprehensive-earth-data
  slug: scholarmuse-ai-get-comprehensive-earth-data
  url: https://artifacts.apis.io/scholarmuse-ai/skills/scholarmuse-ai-get-comprehensive-earth-data.md
slug: scholarmuse-ai
tags:
- Academic
- Artificial Intelligence
- Research
- Tools
- Citations
website: https://scholarmuse.ai/
---
