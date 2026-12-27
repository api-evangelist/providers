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
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Bezal Agentic Access
  operation_count: 6
  slug: bezal-ai-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://bezal.ai/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Businesses API from Bezal — 2 operation(s) for businesses.
  name: Bezal Businesses API
  slug: bezal-ai-businesses-api
- baseURL: https://bezal.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Categories API from Bezal — 1 operation(s) for categories.
  name: Bezal Categories API
  slug: bezal-ai-categories-api
- baseURL: https://bezal.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Bezal — 1 operation(s) for health.
  name: Bezal Health API
  slug: bezal-ai-health-api
- baseURL: https://bezal.ai/api/v1
  baseurl_source: declared
  description: The Requests API from Bezal — 1 operation(s) for requests.
  name: Bezal Requests API
  slug: bezal-ai-requests-api
- baseURL: https://bezal.ai/api/v1
  baseurl_source: declared
  description: The Open API API from Bezal — 1 operation(s) for open api.
  name: Bezal Open API
  slug: bezal-ai-open-api-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/bezal-ai/agentic-access/bezal-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bezal-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bezal-ai/rules/bezal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/bezal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/bezal-ai/json-ld/bezal-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bezal-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/bezal-ai/vocabulary/bezal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bezal-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bezal-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bezal-ai/data-model/bezal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bezal-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/bezal-ai/errors/bezal-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bezal-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bezal-ai/conformance/bezal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bezal-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bezal-ai/llms/bezal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bezal-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/bezal-ai/well-known/bezal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bezal-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bezal-ai/hosts/bezal-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bezal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bezal-ai/vendors/bezal-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bezal-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://bezal.ai/login
- group: auth
  href: https://artifacts.apis.io/bezal-ai/authentication/bezal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bezal-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bezal-ai/security/bezal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bezal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bezal.ai/
created: '2026-11-02'
description: Bezal provides an AI‑powered platform that acts as a virtual operations manager for local businesses. Their AI assistant, Jewel, helps find clients, drafts outreach, manages contacts, and runs back‑office tasks through simple conversational interactions, aiming to streamline lead generation and customer engagement for small enterprises.
image: https://bezal.ai/opengraph-image?eafa2e7f5d50e988
json_schemas:
- name: Business
  property_count: 19
  slug: bezal-ai-business
- name: Category
  property_count: 2
  slug: bezal-ai-category
- name: Health
  property_count: 4
  slug: bezal-ai-health
jsonld:
- class_count: 5
  name: Bezal Ai Context
  property_count: 27
  slug: bezal-ai-context
layout: provider
modified: '2026-11-02'
name: Bezal
nav: Providers
network: true
overview: 'Bezal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Businesses API, Categories API, Health API, and 2 more. Tagged areas include Company, Artificial Intelligence, Software-as-a-Service, Local Business, and Lead Generation.


  The Bezal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bezal''s developer surface includes authentication and 15 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Bezal API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: bezal-ai-rules
score:
  band: thin
  composite: 30.1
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
    base: 31.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 13.4
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
  name: Bezal Authentication
  slug: bezal-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Bezal Domain Security
  slug: bezal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: bezal-ai-create-quote-request
  slug: bezal-ai-create-quote-request
  url: https://artifacts.apis.io/bezal-ai/skills/bezal-ai-create-quote-request.md
slug: bezal-ai
tags:
- Company
- Artificial Intelligence
- Software-as-a-Service
- Local Business
- Lead Generation
- Automation
website: https://bezal.ai/
---
