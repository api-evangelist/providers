---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: verified
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
  score: 42.0
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: GetIntel API provides access to brand visibility, AI answers, competitor data, and other marketing insights. Documentation at https://getintel.ai/docs/api/reference/.
  name: GetIntel API
  slug: getintel-api
- description: 'GetIntel api API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GetIntel api API
  slug: api-api
- description: 'GetIntel core API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GetIntel core API
  slug: core-api
- description: 'GetIntel v1 API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GetIntel v1 API
  slug: v1-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/getintel-ai/capabilities/getintel-ai-capability-edges.yml
  title: GetIntel Business Capability Map
  type: CapabilityMap
  url: capabilities/getintel-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getintel-ai/plans/getintel-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getintel-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getintel-ai/rules/getintel-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getintel-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getintel-ai/json-ld/getintel-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getintel-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/getintel-ai/vocabulary/getintel-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getintel-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getintel-ai/data-model/getintel-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getintel-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getintel-ai/authentication/getintel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getintel-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/getintel-ai/conformance/getintel-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getintel-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getintel-ai/llms/getintel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getintel-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/getintel-ai/a2a/getintel-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getintel-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getintel-ai/well-known/getintel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getintel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getintel-ai/hosts/getintel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getintel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getintel-ai/vendors/getintel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getintel-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getintel.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getintel.ai/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://getintel.ai/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://getintel.ai/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://getintel.ai/docs/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://getintel.ai/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/getintel-ai/security/getintel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getintel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getintel.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getintel.ai/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://getintel.ai/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://getintel.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://getintel.ai/blog/
- group: start
  href: https://app.getintel.ai/signup?ref=navbar_cta
  title: ''
  type: SignUp
  url: https://app.getintel.ai/signup?ref=navbar_cta&utm_source=landing&utm_medium=navbar&utm_campaign=founding
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getintel.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-10'
  detail: Documentation provides OpenAPI version info but no downloadable spec file.
  evidence:
  - status: 200
    url: https://getintel.ai/docs/api/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GetIntel provides an AI visibility scoring platform that tracks how large language models like ChatGPT, Claude, and Perplexity reference your brand, content, and products across the web. It offers dashboards, competitor analysis, and actionable insights for founders, agencies, and marketing teams to improve AI-driven discovery and mitigate misinformation. The service includes features such as topic scoring, market visibility, AI traffic analytics, and automated fix recommendations.
image: https://getintel.ai/og-image.png
json_schemas:
- name: GetAnswersResponse
  property_count: 8
  slug: getintel-ai-get-answers-response
- name: GetApiV1TopicsResponse
  property_count: 2
  slug: getintel-ai-get-api-v1-topics-response
- name: GetBrandsResponse
  property_count: 2
  slug: getintel-ai-get-brands-response
- name: GetMarketsResponse
  property_count: 2
  slug: getintel-ai-get-markets-response
- name: GetPagesResponse
  property_count: 5
  slug: getintel-ai-get-pages-response
- name: GetPitchesResponse
  property_count: 2
  slug: getintel-ai-get-pitches-response
- name: GetRedditResponse
  property_count: 5
  slug: getintel-ai-get-reddit-response
- name: GetTasksIdResponse
  property_count: 10
  slug: getintel-ai-get-tasks-id-response
- name: GetTasksResponse
  property_count: 8
  slug: getintel-ai-get-tasks-response
- name: GetTopicsIdResponse
  property_count: 10
  slug: getintel-ai-get-topics-id-response
- name: GetTopicsResponse
  property_count: 8
  slug: getintel-ai-get-topics-response
- name: PostPitchesResponse
  property_count: 2
  slug: getintel-ai-post-pitches-response
jsonld:
- class_count: 12
  name: Getintel Ai Context
  property_count: 11
  slug: getintel-ai-context
layout: provider
modified: '2026-11-09'
name: GetIntel
nav: Providers
network: true
overview: 'GetIntel is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including api API, core API, v1 API, and 1 more. Tagged areas include Artificial Intelligence, Visibility, Marketing, Analytics, and Software-as-a-Service.


  The GetIntel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GetIntel''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: GetIntel Plans Pricing
  plan_count: 7
  slug: getintel-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: GetIntel API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: getintel-ai-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 41.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.65
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.0
    developer_ergonomics: 57.4
    discoverability: 82.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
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
screenshot: https://apis.io/screenshots/getintel-ai/getintel-ai-2026-12-08T212106.png
security:
- kind: authentication
  name: GetIntel Authentication
  slug: getintel-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GetIntel Domain Security
  slug: getintel-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getintel-ai
tags:
- Artificial Intelligence
- Visibility
- Marketing
- Analytics
- Software-as-a-Service
website: https://getintel.ai/
---
