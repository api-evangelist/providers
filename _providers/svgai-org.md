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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SVG AI Agentic Access
  operation_count: 4
  slug: svgai-org-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.svgai.org
  baseurl_source: declared
  description: Read the authenticated account's credit balance and access.
  name: SVG AI Account API
  slug: svgai-org-account-api
- baseURL: https://www.svgai.org
  baseurl_source: declared
  description: Create or reinterpret artwork; an image reference may be redrawn.
  name: SVG AI Generation API
  slug: svgai-org-generation-api
- baseURL: https://www.svgai.org
  baseurl_source: declared
  description: Trace an existing raster image's shapes and colors into paths.
  name: SVG AI Vectorization API
  slug: svgai-org-vectorization-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/svgai-org/capabilities/svgai-org-capability-edges.yml
  title: SVG AI Business Capability Map
  type: CapabilityMap
  url: capabilities/svgai-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/svgai-org/agentic-access/svgai-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/svgai-org-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/svgai-org/plans/svgai-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/svgai-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/svgai-org/rules/svgai-org-rules.yml
  title: ''
  type: Spectral
  url: rules/svgai-org-rules.yml
- group: design
  href: https://artifacts.apis.io/svgai-org/json-ld/svgai-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/svgai-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/svgai-org/vocabulary/svgai-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/svgai-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/svgai-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/svgai-org/data-model/svgai-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/svgai-org-data-model.yml
- group: auth
  href: https://artifacts.apis.io/svgai-org/authentication/svgai-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/svgai-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/svgai-org/errors/svgai-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/svgai-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/svgai-org/conformance/svgai-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/svgai-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/svgai-org/llms/svgai-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/svgai-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/svgai-org/well-known/svgai-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svgai-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/svgai-org/hosts/svgai-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svgai-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/svgai-org/vendors/svgai-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/svgai-org-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.svgai.org/login
- group: auth
  href: https://artifacts.apis.io/svgai-org/security/svgai-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svgai-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svgai.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.svgai.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.svgai.org/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.svgai.org/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.svgai.org/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.svgai.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.svgai.org/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.svgai.org/contact
created: '2026-11-25'
description: SVG AI provides an AI-powered SVG generation platform that transforms text prompts and optional reference images into clean, editable vector graphics. Users can create logos, icons, illustrations, patterns, and other design assets, then refine them with AI edits and download in SVG format. The service offers a suite of conversion tools (PNG, JPG, PDF) and a developer API for programmatic access to generation capabilities.
image: https://www.svgai.org/og-home.jpg
json_schemas:
- name: CreditBalance
  property_count: 7
  slug: svgai-org-credit-balance
- name: GenerateRequest
  property_count: 8
  slug: svgai-org-generate-request
- name: GenerationResponse
  property_count: 9
  slug: svgai-org-generation-response
- name: GenerationStatus
  property_count: 4
  slug: svgai-org-generation-status
- name: VectorizationResponse
  property_count: 6
  slug: svgai-org-vectorization-response
- name: VectorizeRequest
  property_count: 3
  slug: svgai-org-vectorize-request
jsonld:
- class_count: 8
  name: Svgai Org Context
  property_count: 29
  slug: svgai-org-context
layout: provider
modified: '2026-11-25'
name: SVG AI
nav: Providers
network: true
overview: 'SVG AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Generation API, and Vectorization API. Tagged areas include Artificial Intelligence, SVG, Graphics, and Generator.


  The SVG AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SVG AI''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 19 more developer resources.'
plans:
- name: SVG AI Plans Pricing
  plan_count: 4
  slug: svgai-org-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: SVG AI API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 1
  slug: svgai-org-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.93
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SVG AI Authentication
  slug: svgai-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SVG AI Domain Security
  slug: svgai-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: svgai-org-generation-workflow
  slug: svgai-org-generation-workflow
  url: https://artifacts.apis.io/svgai-org/skills/svgai-org-generation-workflow.md
slug: svgai-org
tags:
- Artificial Intelligence
- SVG
- Graphics
- Generator
website: https://svgai.org/
---
