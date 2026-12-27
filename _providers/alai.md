---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Alai Agentic Access
  operation_count: 25
  slug: alai-agentic-access
  summary_line: 25 operations · 14 acting
api_count: 1
apis:
- baseURL: https://slides-api.getalai.com
  baseurl_source: declared
  description: The External API API from Alai, for external api.
  name: Alai External API
  slug: alai-external-api-api
- baseURL: https://slides-api.getalai.com
  baseurl_source: declared
  description: The Modern Slides API API from Alai, for modern slides api.
  name: Alai Modern Slides API
  slug: alai-modern-slides-api-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/alai/agentic-access/alai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/alai/plans/alai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alai/rules/alai-rules.yml
  title: ''
  type: Spectral
  url: rules/alai-rules.yml
- group: design
  href: https://artifacts.apis.io/alai/json-ld/alai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alai-context.jsonld
- group: design
  href: https://artifacts.apis.io/alai/vocabulary/alai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alai/data-model/alai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alai-data-model.yml
- group: design
  href: https://artifacts.apis.io/alai/conventions/alai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alai-conventions.yml
- group: design
  href: https://artifacts.apis.io/alai/conventions/alai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alai/authentication/alai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alai-authentication.yml
- group: design
  href: https://artifacts.apis.io/alai/errors/alai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alai/conformance/alai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alai/llms/alai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alai-llms.txt
- group: other
  href: https://artifacts.apis.io/alai/a2a/alai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/alai/well-known/alai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alai-well-known.yml
- group: other
  href: https://artifacts.apis.io/alai/hosts/alai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alai-hosts.yml
- group: other
  href: https://artifacts.apis.io/alai/vendors/alai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getalai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getalai.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://getalai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://getalai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getalai.com/api/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getalai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getalai.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/alai/security/alai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getalai.com
created: '2026-12-08'
description: Alai provides an AI‑powered presentation creation platform that lets users design, refine, and generate professional slide decks instantly. Leveraging advanced machine‑learning models, the service transforms text prompts and raw content into polished visual presentations, offering templates, design suggestions, and collaborative editing tools. The platform targets businesses, educators, and individuals seeking to streamline the creation of high‑quality presentations without extensive design expertise.
image: https://framerusercontent.com/images/L6gWNVRfSb2jfn4fPZ0BrvDAN3k.png
json_schemas:
- name: ExportStatus
  property_count: 8
  slug: alai-export-status
- name: GeneratePresentationInput
  property_count: 7
  slug: alai-generate-presentation-input
- name: ModernApiOperation
  property_count: 10
  slug: alai-modern-api-operation
- name: PresentationGenerationStatus
  property_count: 8
  slug: alai-presentation-generation-status
- name: SlideCreationStatus
  property_count: 9
  slug: alai-slide-creation-status
- name: TranscriptStatus
  property_count: 8
  slug: alai-transcript-status
jsonld:
- class_count: 53
  name: Alai Context
  property_count: 85
  slug: alai-context
layout: provider
modified: '2026-12-08'
name: Alai
nav: Providers
network: true
overview: 'Alai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: External API and Modern Slides API. Tagged areas include Artificial Intelligence, Presentation, Software-as-a-Service, Productivity, and Design.


  The Alai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alai''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 20 more developer resources.'
plans:
- name: Alai Plans Pricing
  plan_count: 4
  slug: alai-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Alai API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: alai-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Alai Authentication
  slug: alai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alai Domain Security
  slug: alai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-presentation
  slug: alai-get-presentation
  url: https://artifacts.apis.io/alai/skills/alai-get-presentation.md
slug: alai
tags:
- Artificial Intelligence
- Presentation
- Software-as-a-Service
- Productivity
- Design
website: https://getalai.com
---
