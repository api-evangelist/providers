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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 34.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer API for generating and managing flowchart diagrams.
  name: FlowchartAI API
  slug: flowchartai-api
- baseURL: https://flowchartai.org/api/v1
  baseurl_source: declared
  description: Generate, edit, save and export owned native draw.io diagrams using the existing FlowchartAI account. API keys cannot sign in to the website. AI requests execute synchronously for up to 240 seconds; d
  name: FlowchartAI Developer API V1 API
  slug: flowchartai-developer-api-v1-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/flowchartai-org/rules/flowchartai-org-rules.yml
  title: ''
  type: Spectral
  url: rules/flowchartai-org-rules.yml
- group: design
  href: https://artifacts.apis.io/flowchartai-org/json-ld/flowchartai-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowchartai-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowchartai-org/vocabulary/flowchartai-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowchartai-org-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/flowchartai-org/plans/flowchartai-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowchartai-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flowchartai-org/data-model/flowchartai-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowchartai-org-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flowchartai-org/changelog/flowchartai-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flowchartai-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/flowchartai-org/conventions/flowchartai-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flowchartai-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/flowchartai-org/conventions/flowchartai-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flowchartai-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/flowchartai-org/errors/flowchartai-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flowchartai-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flowchartai-org/conformance/flowchartai-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowchartai-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowchartai-org/llms/flowchartai-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowchartai-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/flowchartai-org/well-known/flowchartai-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowchartai-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowchartai-org/hosts/flowchartai-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowchartai-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowchartai-org/vendors/flowchartai-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowchartai-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flowchartai.org/terms
- group: start
  title: ''
  type: SignUp
  url: https://flowchartai.org/auth/register?callbackUrl=%2Fcanvas
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flowchartai.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://flowchartai.org/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://flowchartai.org/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://flowchartai.org/developers/docs
- group: auth
  href: https://artifacts.apis.io/flowchartai-org/security/flowchartai-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowchartai-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowchartai.org/
- group: company
  title: ''
  type: Blog
  url: https://flowchartai.org/blog
- group: other
  title: ''
  type: Image
  url: https://flowchartai.org/og.png
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://flowchartai.org/api/mcp
  - status: 200
    url: https://flowchartai.org/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: FlowChart AI provides an online service that converts text briefs or reference images into editable flowcharts instantly. Users can input a quick description or upload an image, and the platform generates a draft flowchart that can be refined, saved, and exported in various formats within minutes. The tool aims to streamline diagram creation for brainstorming, documentation, and workflow visualization, offering a fast, AI‑driven alternative to manual drawing.
image: https://flowchartai.org/og.png
json_schemas:
- name: Diagram
  property_count: 8
  slug: flowchartai-org-diagram
- name: Generation
  property_count: 5
  slug: flowchartai-org-generation
- name: NativeDocument
  property_count: 6
  slug: flowchartai-org-native-document
- name: Save
  property_count: 3
  slug: flowchartai-org-save
- name: Task
  property_count: 11
  slug: flowchartai-org-task
jsonld:
- class_count: 6
  name: Flowchartai Org Context
  property_count: 27
  slug: flowchartai-org-context
layout: provider
modified: '2026-11-08'
name: FlowChart AI
nav: Providers
network: true
overview: 'FlowChart AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including FlowchartAI Developer API V1 API, and 1 more. Tagged areas include Artificial Intelligence, Diagram, Flowchart, Productivity, and Automation.


  The FlowChart AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlowChart AI''s developer surface includes changelog, signup flow, pricing, API reference, engineering blog, and 19 more developer resources.'
plans:
- name: FlowChart AI Plans Pricing
  plan_count: 5
  slug: flowchartai-org-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: FlowChart AI API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: flowchartai-org-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.52
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flowchartai-org/flowchartai-org-2026-12-08T210041.png
security:
- kind: domain-security
  name: FlowChart AI Domain Security
  slug: flowchartai-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: flowchartai-org
tags:
- Artificial Intelligence
- Diagram
- Flowchart
- Productivity
- Automation
- Company
website: https://flowchartai.org/
---
