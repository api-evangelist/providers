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
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vmotif Agentic Access
  operation_count: 8
  slug: vmotif-com-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://vmotif.com/api/v1
  baseurl_source: declared
  description: Models and account usage.
  name: Vmotif Catalog API
  slug: vmotif-com-catalog-api
- baseURL: https://vmotif.com/api/v1
  baseurl_source: declared
  description: Single image or code generations.
  name: Vmotif Generations API
  slug: vmotif-com-generations-api
- baseURL: https://vmotif.com/api/v1
  baseurl_source: declared
  description: 'Server-side image utilities: convert, compress, trim.'
  name: Vmotif Images API
  slug: vmotif-com-images-api
- baseURL: https://vmotif.com/api/v1
  baseurl_source: declared
  description: List workflows and run them server-side.
  name: Vmotif Workflows API
  slug: vmotif-com-workflows-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/vmotif-com/capabilities/vmotif-com-capability-edges.yml
  title: Vmotif Business Capability Map
  type: CapabilityMap
  url: capabilities/vmotif-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vmotif-com/agentic-access/vmotif-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vmotif-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vmotif-com/plans/vmotif-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vmotif-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vmotif-com/rules/vmotif-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vmotif-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vmotif-com/json-ld/vmotif-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vmotif-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vmotif-com/vocabulary/vmotif-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vmotif-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vmotif-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vmotif-com/data-model/vmotif-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vmotif-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vmotif-com/conventions/vmotif-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vmotif-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vmotif-com/conventions/vmotif-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vmotif-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vmotif-com/errors/vmotif-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vmotif-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vmotif-com/conformance/vmotif-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vmotif-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/vmotif-com/hosts/vmotif-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vmotif-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vmotif-com/vendors/vmotif-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vmotif-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://vmotif.com/app/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vmotif
- group: auth
  href: https://artifacts.apis.io/vmotif-com/authentication/vmotif-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vmotif-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vmotif-com/security/vmotif-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vmotif-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vmotif.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vmotif.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vmotif.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://vmotif.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vmotif.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vmotif.com/privacy
created: '2026-11-28'
description: Vmotif provides a visual, node‑based workspace that lets users design, iterate, and generate creative assets using AI‑powered tools. Users can create workflows that combine image generation, text prompts, and design components, then export the results as assets, code snippets, or shareable links. The platform targets designers, marketers, and developers seeking rapid prototyping and collaborative creation.
image: https://vmotif.com/opengraph-wildflower.png
json_schemas:
- name: GenerationRequest
  property_count: 8
  slug: vmotif-com-generation-request
- name: ImageTransformRequest
  property_count: 3
  slug: vmotif-com-image-transform-request
- name: ImageTransformResult
  property_count: 8
  slug: vmotif-com-image-transform-result
- name: RunAccepted
  property_count: 4
  slug: vmotif-com-run-accepted
- name: Usage
  property_count: 14
  slug: vmotif-com-usage
- name: WorkflowRun
  property_count: 8
  slug: vmotif-com-workflow-run
jsonld:
- class_count: 21
  name: Vmotif Com Context
  property_count: 65
  slug: vmotif-com-context
layout: provider
modified: '2026-11-28'
name: Vmotif
nav: Providers
network: true
overview: 'Vmotif publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Generations API, Images API, and 1 more. Tagged areas include UI Generation and Brand Assets.


  The Vmotif catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vmotif''s developer surface includes authentication, documentation, API reference, pricing, and 20 more developer resources.'
plans:
- name: Vmotif Plans Pricing
  plan_count: 2
  slug: vmotif-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Vmotif API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: vmotif-com-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.86
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 34.2
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vmotif Authentication
  slug: vmotif-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vmotif Domain Security
  slug: vmotif-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: vmotif-com-main
  slug: vmotif-com-main
  url: https://artifacts.apis.io/vmotif-com/skills/vmotif-com-main.md
slug: vmotif-com
tags:
- UI Generation
- Brand Assets
website: https://vmotif.com/
---
