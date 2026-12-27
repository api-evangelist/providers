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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Pixnovia Agentic Access
  operation_count: 3
  slug: pixnovia-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://pixnovia.com
  baseurl_source: declared
  description: Create, monitor, and retrieve AI-generated videos
  name: Pixnovia Video Generation API
  slug: pixnovia-com-video-generation-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/pixnovia-com/capabilities/pixnovia-com-capability-edges.yml
  title: Pixnovia Business Capability Map
  type: CapabilityMap
  url: capabilities/pixnovia-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pixnovia-com/agentic-access/pixnovia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixnovia-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pixnovia-com/rules/pixnovia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pixnovia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pixnovia-com/json-ld/pixnovia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixnovia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixnovia-com/vocabulary/pixnovia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixnovia-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pixnovia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pixnovia-com/data-model/pixnovia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixnovia-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pixnovia-com/errors/pixnovia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pixnovia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pixnovia-com/conformance/pixnovia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixnovia-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/pixnovia-com/hosts/pixnovia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixnovia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixnovia-com/vendors/pixnovia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixnovia-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://pixnovia.com/login/
- group: auth
  href: https://artifacts.apis.io/pixnovia-com/authentication/pixnovia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixnovia-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pixnovia-com/security/pixnovia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixnovia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixnovia.com
- group: docs
  title: ''
  type: Documentation
  url: https://pixnovia.com/api/docs
- group: company
  title: ''
  type: Blog
  url: https://pixnovia.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixnovia.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixnovia.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://pixnovia.com/contact
created: '2026-11-22'
description: 'Pixnovia H3 Video API is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://pixnovia.com/assets/images/og-default.jpg
json_schemas:
- name: TaskStatusResponse
  property_count: 9
  slug: pixnovia-com-task-status-response
- name: VideoGenerateRequest
  property_count: 5
  slug: pixnovia-com-video-generate-request
- name: VideoGenerateResponse
  property_count: 4
  slug: pixnovia-com-video-generate-response
jsonld:
- class_count: 3
  name: Pixnovia Com Context
  property_count: 15
  slug: pixnovia-com-context
layout: provider
modified: '2026-11-22'
name: Pixnovia
nav: Providers
network: true
overview: 'Pixnovia publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Video Generation API. Tagged areas include AI Video Generation, Pay-as-you-go, Developer API, and Commercial Rights.


  The Pixnovia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixnovia''s developer surface includes authentication, documentation, engineering blog, support, and 16 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Pixnovia API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: pixnovia-com-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 69.0
    developer_ergonomics: 27.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pixnovia Authentication
  slug: pixnovia-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pixnovia Domain Security
  slug: pixnovia-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: pixnovia-com-video-generation
  slug: pixnovia-com-video-generation
  url: https://artifacts.apis.io/pixnovia-com/skills/pixnovia-com-video-generation.md
slug: pixnovia-com
tags:
- AI Video Generation
- Pay-as-you-go
- Developer API
- Commercial Rights
website: https://pixnovia.com
---
