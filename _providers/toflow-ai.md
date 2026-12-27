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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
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
    pagination_ratio: false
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
  score: 33.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for toflow.ai providing endpoints for AI‑native outreach platform.
  name: toflow-ai API
  slug: toflow-ai-api-2
- baseURL: https://api.toflow.ai
  baseurl_source: declared
  description: Toflow AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Toflow AI API
  slug: toflow-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/toflow-ai/capabilities/toflow-ai-capability-edges.yml
  title: Toflow AI Business Capability Map
  type: CapabilityMap
  url: capabilities/toflow-ai-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toflow.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toflow.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/toflow-ai/plans/toflow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toflow-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toflow-ai/rules/toflow-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/toflow-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/toflow-ai/json-ld/toflow-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toflow-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/toflow-ai/vocabulary/toflow-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toflow-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/toflow-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/toflow-ai/data-model/toflow-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toflow-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/toflow-ai/conformance/toflow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toflow-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toflow-ai/llms/toflow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toflow-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/toflow-ai/well-known/toflow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toflow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/toflow-ai/hosts/toflow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toflow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/toflow-ai/vendors/toflow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toflow-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/toflow-ai/packages/toflow-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/toflow-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/toflow-ai/packages/toflow-ai-packages.yml
  title: ''
  type: Packages
  url: packages/toflow-ai-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.toflow.ai/signup?from=%2F
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/toflow-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://toflow.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://toflow.ai/blog/claude-linkedin-connector
- group: auth
  href: https://artifacts.apis.io/toflow-ai/security/toflow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toflow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toflow.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://toflow.ai/mcp-docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://toflow.ai/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://toflow.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://toflow.ai/blog
coverage:
  checked: '2026-11-26'
  detail: API docs are served as a JavaScript‑rendered Next.js app with no static OpenAPI spec available.
  evidence:
  - status: 307
    url: https://toflow.ai/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Toflow AI provides an AI‑native outreach platform that automates LinkedIn connection requests, messaging, email and WhatsApp sequences. Users can connect the service to large language models such as Claude, ChatGPT, Grok, Muse, Dots, and Gemini to generate personalized outreach prompts. The platform also offers email and phone verification, lead enrichment, and a suite of AI agents for prospecting, lead scoring, account research, and inbox management, all accessible via a web UI and MCP integration.
image: https://toflow.ai/opengraph-image?d0e403c02d8ff745
json_schemas:
- name: GetCrmApiV1CompaniesResponse
  property_count: 4
  slug: toflow-ai-get-crm-api-v1-companies-response
- name: GetCrmApiV1ListsResponse
  property_count: 4
  slug: toflow-ai-get-crm-api-v1-lists-response
- name: GetCrmApiV1PeopleResponse
  property_count: 4
  slug: toflow-ai-get-crm-api-v1-people-response
- name: PostCrmApiV1RecordsResourcetypeFilterRequest
  property_count: 8
  slug: toflow-ai-post-crm-api-v1-records-resourcetype-filter-request
- name: PostCrmApiV1RecordsResourcetypeFilterResponse
  property_count: 4
  slug: toflow-ai-post-crm-api-v1-records-resourcetype-filter-response
- name: PutCrmApiV1RecordsResourcetypeResourceidRequest
  property_count: 2
  slug: toflow-ai-put-crm-api-v1-records-resourcetype-resourceid-request
jsonld:
- class_count: 25
  name: Toflow Ai Context
  property_count: 22
  slug: toflow-ai-context
layout: provider
modified: '2026-11-26'
name: Toflow AI
nav: Providers
network: true
overview: 'Toflow AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Sales, Outreach, and LinkedIn.


  The Toflow AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Toflow AI''s developer surface includes signup flow, changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Toflow AI Plans Pricing
  plan_count: 3
  slug: toflow-ai-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Toflow AI API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: toflow-ai-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 35.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.48
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 43.5
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
  name: Toflow AI Domain Security
  slug: toflow-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: toflow-ai
tags:
- Artificial Intelligence
- Automation
- Sales
- Outreach
- LinkedIn
website: https://toflow.ai/
---
