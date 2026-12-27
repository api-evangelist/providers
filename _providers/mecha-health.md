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
    agent_skills: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Mecha Health Agentic Access
  operation_count: 1
  slug: mecha-health-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.mecha-health.ai
  baseurl_source: declared
  description: The Models API from Mecha Health, for models.
  name: Mecha Health Models API
  slug: mecha-health-models-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/mecha-health/capabilities/mecha-health-capability-edges.yml
  title: Mecha Health Business Capability Map
  type: CapabilityMap
  url: capabilities/mecha-health-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mecha-health/overlays/mecha-health-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mecha-health-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mecha-health/agentic-access/mecha-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mecha-health-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mecha-health/rules/mecha-health-rules.yml
  title: ''
  type: Spectral
  url: rules/mecha-health-rules.yml
- group: design
  href: https://artifacts.apis.io/mecha-health/json-ld/mecha-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mecha-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/mecha-health/vocabulary/mecha-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mecha-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mecha-health/data-model/mecha-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mecha-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/mecha-health/conventions/mecha-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mecha-health-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mecha-health/authentication/mecha-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mecha-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/mecha-health/lifecycle/mecha-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mecha-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mecha-health/errors/mecha-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mecha-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mecha-health/conformance/mecha-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mecha-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mecha-health/llms/mecha-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mecha-health-llms.txt
- group: other
  href: https://artifacts.apis.io/mecha-health/a2a/mecha-health-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mecha-health-a2a.yml
- group: other
  href: https://artifacts.apis.io/mecha-health/hosts/mecha-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mecha-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/mecha-health/vendors/mecha-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mecha-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mecha-health/security/mecha-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mecha-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mecha-health.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mecha-health.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mecha-health.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mecha-health.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://mecha-health.ai/blog
- group: company
  title: ''
  type: About
  url: https://mecha-health.ai/about-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mecha-health
- group: other
  title: ''
  type: X
  url: https://x.com/MechaHealth
- group: operate
  title: ''
  type: Support
  url: mailto:nina@mecha-health.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mecha-health
created: '2026-12-09'
description: Mecha Health is a San Francisco applied AI lab (YC W25) building foundation models for radiology that read medical images and draft radiology reports for physician review. Its products include mecha Glass, a computer-use agent that brings AI features into existing radiology software, and mecha Wayfinder, alongside the mecha XR, CT and MR models. Developers reach MechaNet, its chest X-ray foundation model, through a bearer-token REST API that returns the findings section of a report from a Base64-encoded image.
image: https://iwxsqvvglgsvjdphnhyz.supabase.co/storage/v1/object/public/website-assets/brand/mecha/flow-blocks-mark-v1.svg
json_schemas:
- name: CXRInterpretation
  property_count: 1
  slug: mecha-health-cxrinterpretation
- name: ImageInput
  property_count: 2
  slug: mecha-health-image-input
jsonld:
- class_count: 3
  name: Mecha Health Context
  property_count: 5
  slug: mecha-health-context
layout: provider
modified: '2026-12-09'
name: Mecha Health
nav: Providers
network: true
overview: 'Mecha Health publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Models API. Tagged areas include Company, Healthcare, Medical Imaging, Radiology, and Artificial Intelligence.


  The Mecha Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mecha Health''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, and 21 more developer resources.'
plans:
- name: Mecha Health Plans Pricing
  plan_count: 0
  slug: mecha-health-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Mecha Health Rate Limits
  slug: mecha-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Mecha Health API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: mecha-health-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mecha Health Authentication
  slug: mecha-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mecha Health Domain Security
  slug: mecha-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mecha-health
tags:
- Company
- Healthcare
- Medical Imaging
- Radiology
- Artificial Intelligence
- Foundation Models
- Machine Learning
website: https://www.mecha-health.ai/
---
