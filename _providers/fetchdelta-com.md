---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FetchDelta Agentic Access
  operation_count: 4
  slug: fetchdelta-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://fetchdelta.com
  baseurl_source: declared
  description: Free capability and health endpoints
  name: FetchDelta Meta API
  slug: fetchdelta-com-meta-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/fetchdelta-com/agentic-access/fetchdelta-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fetchdelta-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fetchdelta-com/plans/fetchdelta-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fetchdelta-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/rules/fetchdelta-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fetchdelta-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/json-ld/fetchdelta-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fetchdelta-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/vocabulary/fetchdelta-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fetchdelta-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fetchdelta-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/data-model/fetchdelta-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fetchdelta-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/fetchdelta-com/conformance/fetchdelta-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetchdelta-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetchdelta-com/llms/fetchdelta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetchdelta-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fetchdelta-com/a2a/fetchdelta-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fetchdelta-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fetchdelta-com/well-known/fetchdelta-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fetchdelta-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fetchdelta-com/hosts/fetchdelta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fetchdelta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetchdelta-com/vendors/fetchdelta-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fetchdelta-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://fetchdelta.com/docs
- group: auth
  href: https://artifacts.apis.io/fetchdelta-com/security/fetchdelta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetchdelta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetchdelta.com/
- group: docs
  title: ''
  type: APIReference
  url: https://fetchdelta.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://fetchdelta.com/skill.md
- group: commercial
  title: ''
  type: Pricing
  url: https://fetchdelta.com/pricing
- group: operate
  title: ''
  type: Support
  url: mailto:support@fetchdelta.com
created: '2026-11-07'
description: FetchDelta provides public page data and prepaid daily watches for AI agents, offering API endpoints to resolve pages, compare changes, extract pricing information, and monitor pages over time. Users pay per request in USDC, with transparent pricing and a developer-friendly interface.
jsonld:
- class_count: 10
  name: Fetchdelta Com Context
  property_count: 41
  slug: fetchdelta-com-context
layout: provider
modified: '2026-11-07'
name: FetchDelta
nav: Providers
network: true
overview: 'FetchDelta publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Meta API. Tagged areas include Company, Artificial Intelligence, Data, and Pricing.


  The FetchDelta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FetchDelta''s developer surface includes documentation, API reference, getting-started guide, pricing, support, and 15 more developer resources.'
plans:
- name: FetchDelta Plans Pricing
  plan_count: 4
  slug: fetchdelta-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: FetchDelta API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: fetchdelta-com-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 34.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.6
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 31.5
    contract_governance: 22.0
    contract_quality: 51.5
    developer_ergonomics: 34.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: FetchDelta Domain Security
  slug: fetchdelta-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: fetchdelta-com-skill
  slug: fetchdelta-com-skill
slug: fetchdelta-com
tags:
- Company
- Artificial Intelligence
- Data
- Pricing
website: https://fetchdelta.com/
---
