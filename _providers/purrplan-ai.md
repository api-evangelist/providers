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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation is provided at the developer portal but no machine‑readable contract was found.
  name: PurrPlan API
  slug: purrplan-api
- baseURL: https://app.purrplan.ai
  baseurl_source: declared
  description: 'PurrPlan API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: PurrPlan API
  slug: purrplan-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/purrplan-ai/capabilities/purrplan-ai-capability-edges.yml
  title: PurrPlan Business Capability Map
  type: CapabilityMap
  url: capabilities/purrplan-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/purrplan-ai/plans/purrplan-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/purrplan-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/purrplan-ai/rules/purrplan-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/purrplan-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/purrplan-ai/json-ld/purrplan-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/purrplan-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/purrplan-ai/vocabulary/purrplan-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/purrplan-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/purrplan-ai/data-model/purrplan-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/purrplan-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/purrplan-ai/conformance/purrplan-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/purrplan-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/purrplan-ai/llms/purrplan-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/purrplan-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/purrplan-ai/well-known/purrplan-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/purrplan-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/purrplan-ai/hosts/purrplan-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/purrplan-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://purrplan.ai/mentions-legales
- group: operate
  title: ''
  type: Roadmap
  url: https://purrplan.ai/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://purrplan.ai/politique-de-confidentialite
- group: start
  title: ''
  type: Login
  url: https://app.purrplan.ai/app/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://purrplan.ai/seo/guide/developer/twitter/build-audience/
- group: company
  title: ''
  type: Blog
  url: https://purrplan.ai/blog
- group: auth
  href: https://artifacts.apis.io/purrplan-ai/security/purrplan-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/purrplan-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://purrplan.ai/
coverage:
  checked: '2026-11-22'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable contract extraction.
  evidence:
  - status: 200
    url: https://purrplan.ai/en/developpeurs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: PurrPlan is an AI‑powered social media management platform that helps users schedule, optimize and automatically publish posts across up to twelve networks, including Facebook groups and Skool. It offers features such as AI‑generated content, a calendar view, link‑in‑bio tools, browser extensions, and a mobile app, with pricing starting at €9 per month and a lifetime founder plan.
image: https://purrplan.ai/og-image.png
json_schemas:
- name: PostAppApiWorkspacePostsRequest
  property_count: 6
  slug: purrplan-ai-post-app-api-workspace-posts-request
- name: PostAppApiWorkspacePostsResponse
  property_count: 3
  slug: purrplan-ai-post-app-api-workspace-posts-response
- name: PostWorkspaceAiTextGenerateRequest
  property_count: 2
  slug: purrplan-ai-post-workspace-ai-text-generate-request
- name: PostWorkspaceMediaRequest
  property_count: 1
  slug: purrplan-ai-post-workspace-media-request
- name: PostWorkspacePostsRequest
  property_count: 8
  slug: purrplan-ai-post-workspace-posts-request
- name: PostWorkspacePostsResponse
  property_count: 3
  slug: purrplan-ai-post-workspace-posts-response
jsonld:
- class_count: 8
  name: Purrplan Ai Context
  property_count: 17
  slug: purrplan-ai-context
layout: provider
modified: '2026-11-22'
name: PurrPlan
nav: Providers
network: true
overview: 'PurrPlan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Artificial Intelligence, Automation, Marketing, and Software-as-a-Service.


  The PurrPlan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PurrPlan''s developer surface includes engineering blog and 17 more developer resources.'
plans:
- name: PurrPlan Plans Pricing
  plan_count: 4
  slug: purrplan-ai-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PurrPlan API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: purrplan-ai-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 29.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PurrPlan Domain Security
  slug: purrplan-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: purrplan-ai
tags:
- Social Media
- Artificial Intelligence
- Automation
- Marketing
- Software-as-a-Service
website: https://purrplan.ai/
---
