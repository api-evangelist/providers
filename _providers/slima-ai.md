---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Slima AI platform, documented at the developer docs. No public machine‑readable contract was found.
  name: Slima API
  slug: slima-api
- description: 'Slima API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Slima API
  slug: slima-ai-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/slima-ai/plans/slima-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slima-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/slima-ai/rules/slima-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/slima-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/slima-ai/json-ld/slima-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slima-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/slima-ai/vocabulary/slima-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slima-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/slima-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slima-ai/data-model/slima-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slima-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/slima-ai/changelog/slima-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/slima-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/slima-ai/conformance/slima-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slima-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slima-ai/llms/slima-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slima-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/slima-ai/well-known/slima-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slima-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/slima-ai/hosts/slima-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slima-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/slima-ai/vendors/slima-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slima-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://slima.ai/en/resources/changelog
- group: auth
  href: https://artifacts.apis.io/slima-ai/security/slima-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slima-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/slima-ai/security/slima-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slima-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slima.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://slima.ai/en/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://slima.ai/en/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://slima.ai/en/plans
- group: operate
  title: ''
  type: Support
  url: https://slima.ai/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slima.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slima.ai/en/privacy
coverage:
  checked: '2026-11-24'
  detail: Developer docs are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing known locations.
  evidence:
  - status: 404
    url: https://api.slima.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Slima provides an AI‑powered novel writing platform that helps authors organize, draft, and refine their manuscripts. The service offers tools such as a writing studio, AI beta‑reader, script studio, and collaborative teams, all designed to keep the entire story in one place. Slima emphasizes data privacy, promising that user content is never used to train models and remains under the author’s control.
image: https://slima.ai/og-default.png
json_schemas:
- name: PostV2TokensRequest
  property_count: 2
  slug: slima-ai-post-v2-tokens-request
- name: PostV2TokensResponse
  property_count: 2
  slug: slima-ai-post-v2-tokens-response
jsonld:
- class_count: 2
  name: Slima Ai Context
  property_count: 4
  slug: slima-ai-context
layout: provider
modified: '2026-11-24'
name: Slima
nav: Providers
network: true
overview: 'Slima is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Writing, Software-as-a-Service, Collaboration, and Privacy.


  The Slima catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slima''s developer surface includes changelog, documentation, getting-started guide, pricing, support, and 17 more developer resources.'
plans:
- name: Slima Plans Pricing
  plan_count: 4
  slug: slima-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Slima API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: slima-ai-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 32.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 31.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slima Domain Security
  slug: slima-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slima-ai
tags:
- Artificial Intelligence
- Writing
- Software-as-a-Service
- Collaboration
- Privacy
- Company
website: https://slima.ai/
---
