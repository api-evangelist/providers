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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Patent Data Agentic Access
  operation_count: 35
  slug: patentdata-ai-agentic-access
  summary_line: 35 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.patentdata.ai
  baseurl_source: declared
  description: The billing API from Patent Data — 5 operation(s) for billing.
  name: Patent Data Billing API
  slug: patentdata-ai-billing-api
- baseURL: https://api.patentdata.ai
  baseurl_source: declared
  description: Health and discovery documents.
  name: Patent Data Meta API
  slug: patentdata-ai-meta-api
- baseURL: https://api.patentdata.ai
  baseurl_source: declared
  description: The monitors API from Patent Data — 3 operation(s) for monitors.
  name: Patent Data Monitors API
  slug: patentdata-ai-monitors-api
- baseURL: https://api.patentdata.ai
  baseurl_source: declared
  description: Application status, timelines, ownership, PTAB, maintenance, entities.
  name: Patent Data patent status API
  slug: patentdata-ai-patent-status-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/patentdata-ai/agentic-access/patentdata-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patentdata-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/patentdata-ai/rules/patentdata-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/patentdata-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/patentdata-ai/json-ld/patentdata-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/patentdata-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/patentdata-ai/vocabulary/patentdata-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patentdata-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/patentdata-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/patentdata-ai/data-model/patentdata-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patentdata-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/patentdata-ai/errors/patentdata-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/patentdata-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/patentdata-ai/conformance/patentdata-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patentdata-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/patentdata-ai/llms/patentdata-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patentdata-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/patentdata-ai/hosts/patentdata-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patentdata-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/patentdata-ai/authentication/patentdata-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patentdata-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/patentdata-ai/security/patentdata-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patentdata-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patentdata.ai/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@patentdata.ai
created: '2026-11-20'
description: Patent Data provides comprehensive US patent data for AI agents, including application status, office actions, ownership details, PTAB proceedings, and maintenance information for every US patent application since 2001. The platform offers searchable, structured data to enable developers to integrate patent insights into AI-driven tools and analytics.
json_schemas:
- name: CheckoutIn
  property_count: 1
  slug: patentdata-ai-checkout-in
- name: KeyIn
  property_count: 1
  slug: patentdata-ai-key-in
- name: MonitorIn
  property_count: 4
  slug: patentdata-ai-monitor-in
- name: SignupIn
  property_count: 2
  slug: patentdata-ai-signup-in
- name: StatusBatchIn
  property_count: 1
  slug: patentdata-ai-status-batch-in
jsonld:
- class_count: 8
  name: Patentdata Ai Context
  property_count: 17
  slug: patentdata-ai-context
layout: provider
modified: '2026-11-20'
name: Patent Data
nav: Providers
network: true
overview: 'Patent Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing API, Meta API, Monitors API, and 1 more. Tagged areas include Patents, Data, Artificial Intelligence, US, and Technology.


  The Patent Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Patent Data''s developer surface includes authentication, support, and 12 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Patent Data API Rules
  rule_count: 51
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 3
  slug: patentdata-ai-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 18.0
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Patent Data Authentication
  slug: patentdata-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Patent Data Domain Security
  slug: patentdata-ai-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: get-patent
  slug: patentdata-ai-get-patent
  url: https://artifacts.apis.io/patentdata-ai/skills/patentdata-ai-get-patent.md
slug: patentdata-ai
tags:
- Patents
- Data
- Artificial Intelligence
- US
- Technology
website: https://patentdata.ai/
---
