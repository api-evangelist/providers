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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Eyepup provides an API for its agentic web analytics platform, as described in the developer portal.
  name: Eyepup API
  slug: eyepup-api
- description: 'Eyepup API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Eyepup API
  slug: eyepup-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/eyepup-com/capabilities/eyepup-com-capability-edges.yml
  title: Eyepup Business Capability Map
  type: CapabilityMap
  url: capabilities/eyepup-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/eyepup-com/plans/eyepup-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eyepup-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eyepup-com/rules/eyepup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eyepup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eyepup-com/json-ld/eyepup-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eyepup-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/eyepup-com/vocabulary/eyepup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eyepup-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eyepup-com/data-model/eyepup-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eyepup-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/eyepup-com/cli/eyepup-com-cli.yml
  title: ''
  type: CLI
  url: cli/eyepup-com-cli.yml
- group: design
  href: https://artifacts.apis.io/eyepup-com/conformance/eyepup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eyepup-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eyepup-com/llms/eyepup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eyepup-com-llms.txt
- group: other
  href: https://artifacts.apis.io/eyepup-com/hosts/eyepup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eyepup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eyepup-com/vendors/eyepup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eyepup-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://eyepup.com/pricing
- group: start
  title: ''
  type: Login
  url: https://eyepup.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eyepup.com/for/developers
- group: company
  title: ''
  type: Blog
  url: https://eyepup.com/blog
- group: auth
  href: https://artifacts.apis.io/eyepup-com/security/eyepup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eyepup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eyepup.com/
coverage:
  checked: '2026-11-07'
  detail: Developer portal provides documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 0
    url: https://api.eyepup.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Eyepup provides agentic web analytics, using AI agents to monitor visitor sessions, generate investigative reports, and suggest improvements. The platform integrates with Claude Code, Cursor, and Codex, offering a free tier for setup and targeting developers seeking automated analytics and optimization.
image: https://eyepup.com/icon-512.png
json_schemas:
- name: PostIConversionRequest
  property_count: 5
  slug: eyepup-com-post-iconversion-request
- name: PostIEventRequest
  property_count: 3
  slug: eyepup-com-post-ievent-request
- name: PostIIdentifyRequest
  property_count: 4
  slug: eyepup-com-post-iidentify-request
jsonld:
- class_count: 3
  name: Eyepup Com Context
  property_count: 8
  slug: eyepup-com-context
layout: provider
modified: '2026-11-07'
name: Eyepup
nav: Providers
network: true
overview: 'Eyepup is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Artificial Intelligence, Web Analytics, Software-as-a-Service, and Monitoring.


  The Eyepup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eyepup''s developer surface includes CLI, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Eyepup Plans Pricing
  plan_count: 4
  slug: eyepup-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Eyepup API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: eyepup-com-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 27.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.0
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eyepup Domain Security
  slug: eyepup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eyepup-com
tags:
- Analytics
- Artificial Intelligence
- Web Analytics
- Software-as-a-Service
- Monitoring
website: https://eyepup.com/
---
