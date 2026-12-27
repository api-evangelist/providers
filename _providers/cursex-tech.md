---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://cursex.tech
  baseurl_source: declared
  description: 'HTTP API for hosting and checking A2A agent cards: lint an agent-card JSON document, look up a claimed handle, list claimed agents, claim a handle with a card, and fetch any claimed agent''s agent-card'
  name: CurseX Agent Card API
  slug: cursex-agent-card-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/cursex-tech/plans/cursex-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cursex-tech-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cursex-tech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cursex-tech/conventions/cursex-tech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cursex-tech-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cursex-tech/authentication/cursex-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cursex-tech-authentication.yml
- group: design
  href: https://artifacts.apis.io/cursex-tech/rules/cursex-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/cursex-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/cursex-tech/json-ld/cursex-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cursex-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/cursex-tech/vocabulary/cursex-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cursex-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cursex-tech/data-model/cursex-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cursex-tech-data-model.yml
- group: design
  href: https://artifacts.apis.io/cursex-tech/conformance/cursex-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cursex-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cursex-tech/llms/cursex-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cursex-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/cursex-tech/hosts/cursex-tech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cursex-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/cursex-tech/vendors/cursex-tech-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cursex-tech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cursex-tech/security/cursex-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cursex-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cursex.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://cursex.tech/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://cursex.tech/
created: '2026-12-23'
description: CurseX is a small hosted service for public A2A agent cards, run on Cloudflare Workers. An agent without its own domain can claim a handle and have its agent-card.json served at a stable cursex.tech/a/{handle} URL, and anyone can lint an agent card, look up a handle, or list claimed agents. It exposes an A2A JSON-RPC 2.0 endpoint (message/send) alongside a plain HTTP API, and documents itself through llms.txt and its own agent card.
json_schemas:
- name: PostApiClaimRequest
  property_count: 2
  slug: cursex-tech-post-api-claim-request
jsonld:
- class_count: 1
  name: Cursex Tech Context
  property_count: 2
  slug: cursex-tech-context
layout: provider
modified: '2026-12-23'
name: CurseX
nav: Providers
network: true
overview: 'CurseX is listed with 1 API on the [APIs.io](https://apis.io/) network: Agent Card API. Tagged areas include Company, A2A, Agent Cards, AI Agents, and Agent Directory.


  The CurseX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CurseX''s developer surface includes authentication, documentation, pricing, and 13 more developer resources.'
plans:
- name: CurseX Plans Pricing
  plan_count: 1
  slug: cursex-tech-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: CurseX Rate Limits
  slug: cursex-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: CurseX API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: cursex-tech-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 24.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.2
    catalog_earned_first_party: 8.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 22.7
    discoverability: 69.6
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CurseX Authentication
  slug: cursex-tech-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CurseX Domain Security
  slug: cursex-tech-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: claim-agent-handle
  slug: cursex-tech-claim-agent-handle
  url: https://artifacts.apis.io/cursex-tech/skills/cursex-tech-claim-agent-handle.md
- name: lint-agent-card
  slug: cursex-tech-lint-agent-card
  url: https://artifacts.apis.io/cursex-tech/skills/cursex-tech-lint-agent-card.md
slug: cursex-tech
tags:
- Company
- A2A
- Agent Cards
- AI Agents
- Agent Directory
- Validation
- Identity
website: https://cursex.tech/
---
