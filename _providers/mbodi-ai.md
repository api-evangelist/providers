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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Mbodi AI Agentic Access
  operation_count: 9
  slug: mbodi-ai-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.mbodi.ai
  baseurl_source: declared
  description: The Accounts API from Mbodi AI, for accounts.
  name: Mbodi AI Accounts API
  slug: mbodi-ai-accounts-api
- baseURL: https://api.mbodi.ai
  baseurl_source: declared
  description: The Healthz API from Mbodi AI, for healthz.
  name: Mbodi AI Healthz API
  slug: mbodi-ai-healthz-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/mbodi-ai/agentic-access/mbodi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mbodi-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mbodi-ai/rules/mbodi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mbodi-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mbodi-ai/json-ld/mbodi-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mbodi-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mbodi-ai/vocabulary/mbodi-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mbodi-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mbodi-ai/data-model/mbodi-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mbodi-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mbodi-ai/errors/mbodi-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mbodi-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mbodi-ai/conformance/mbodi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mbodi-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/mbodi-ai/hosts/mbodi-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mbodi-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mbodi-ai/security/mbodi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mbodi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mbodi.ai/
created: '2026-12-21'
description: Mbodi AI builds AI-powered robotics platforms that enable machines to learn and adapt like humans. Their technology focuses on robot perception, decision‑making, and autonomous operation, aiming to accelerate the deployment of intelligent robots across industries. The company’s website presents a concise tagline “Make Robots Learn Like Humans” and showcases their vision for advanced, learning‑centric robotics solutions.
image: https://framerusercontent.com/images/RdAA4xhhyFbMGYUkZRO7YOgxPTk.png
json_schemas:
- name: AccountContextResource
  property_count: 2
  slug: mbodi-ai-account-context-resource
jsonld:
- class_count: 3
  name: Mbodi Ai Context
  property_count: 8
  slug: mbodi-ai-context
layout: provider
modified: '2026-12-21'
name: Mbodi AI
nav: Providers
network: true
overview: 'Mbodi AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Accounts API and Healthz API. Tagged areas include Company, Artificial Intelligence, Robotics, Automation, and Machine Learning.


  The Mbodi AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Mbodi AI API Rules
  rule_count: 30
  severity_counts:
    error: 27
    hint: 0
    info: 2
    warn: 1
  slug: mbodi-ai-rules
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 47.7
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Mbodi AI Domain Security
  slug: mbodi-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mbodi-ai
tags:
- Company
- Artificial Intelligence
- Robotics
- Automation
- Machine Learning
website: https://www.mbodi.ai/
---
