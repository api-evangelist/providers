---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Hypotize Agentic Access
  operation_count: 11
  slug: hypotize-ai-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.hypotize.ai/v1
  baseurl_source: declared
  description: Dated notes on an experiment.
  name: Hypotize Comments API
  slug: hypotize-ai-comments-api
- baseURL: https://api.hypotize.ai/v1
  baseurl_source: declared
  description: Ideas, tests in the pipeline and their outcomes. An idea is an experiment in the Idea status.
  name: Hypotize Experiments API
  slug: hypotize-ai-experiments-api
- baseURL: https://api.hypotize.ai/v1
  baseurl_source: declared
  description: Closed experiments with their result and learning.
  name: Hypotize Learnings API
  slug: hypotize-ai-learnings-api
- baseURL: https://api.hypotize.ai/v1
  baseurl_source: declared
  description: Projects you can access.
  name: Hypotize Projects API
  slug: hypotize-ai-projects-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/hypotize-ai/capabilities/hypotize-ai-capability-edges.yml
  title: Hypotize Business Capability Map
  type: CapabilityMap
  url: capabilities/hypotize-ai-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://hypotize.ai/guides/ab-testing-tools
- group: agent
  href: https://artifacts.apis.io/hypotize-ai/agentic-access/hypotize-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hypotize-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hypotize-ai/rules/hypotize-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hypotize-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hypotize-ai/json-ld/hypotize-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hypotize-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hypotize-ai/vocabulary/hypotize-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hypotize-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hypotize-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hypotize-ai/data-model/hypotize-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hypotize-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/hypotize-ai/conventions/hypotize-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hypotize-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/hypotize-ai/conventions/hypotize-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hypotize-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/hypotize-ai/errors/hypotize-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hypotize-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hypotize-ai/conformance/hypotize-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypotize-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hypotize-ai/llms/hypotize-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypotize-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hypotize-ai/well-known/hypotize-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypotize-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypotize-ai/hosts/hypotize-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypotize-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypotize-ai/vendors/hypotize-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypotize-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hypotize.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypotize.ai/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://hypotize.ai/developers
- group: auth
  href: https://artifacts.apis.io/hypotize-ai/authentication/hypotize-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hypotize-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hypotize-ai/security/hypotize-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypotize-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypotize.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://hypotize.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://hypotize.ai/guides/experiment-memory
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hypotize.ai/.well-known/agent-skills/index.json
created: '2026-11-11'
description: Hypotize provides an agent‑native Growth OS that equips teams with a framework, MCP server, skills, and plugins to turn AI agents into disciplined growth hackers. It supports experiment staging, outcome measurement, shared memory of learnings, and integrates with Claude, ChatGPT, Grok Bot, and Cursor to automate growth workflows.
image: https://hypotize.ai/social/home.png
jsonld:
- class_count: 1
  name: Hypotize Ai Context
  property_count: 1
  slug: hypotize-ai-context
layout: provider
modified: '2026-11-11'
name: Hypotize
nav: Providers
network: true
overview: 'Hypotize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Comments API, Experiments API, Learnings API, and 1 more. Tagged areas include Growth, Artificial Intelligence, Automation, Experimentation, and Platform.


  The Hypotize catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hypotize''s developer surface includes documentation, API reference, authentication, pricing, getting-started guide, and 20 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Hypotize API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: hypotize-ai-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hypotize-ai/hypotize-ai-2026-12-08T215657.png
security:
- kind: authentication
  name: Hypotize Authentication
  slug: hypotize-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hypotize Domain Security
  slug: hypotize-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: hypotize-ai-experiment-lifecycle
  slug: hypotize-ai-experiment-lifecycle
  url: https://artifacts.apis.io/hypotize-ai/skills/hypotize-ai-experiment-lifecycle.md
slug: hypotize-ai
tags:
- Growth
- Artificial Intelligence
- Automation
- Experimentation
- Platform
- Company
website: https://hypotize.ai/
---
