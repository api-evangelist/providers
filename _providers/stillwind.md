---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Stillwind Agentic Access
  operation_count: 9
  slug: stillwind-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.stillwind.ai
  baseurl_source: declared
  description: The AI API from Stillwind, for ai.
  name: Stillwind AI API
  slug: stillwind-ai-api
- baseURL: https://api.stillwind.ai
  baseurl_source: declared
  description: The Basic API from Stillwind, for basic.
  name: Stillwind Basic API
  slug: stillwind-basic-api
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/stillwind/integrations/stillwind-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stillwind-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/stillwind/agentic-access/stillwind-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stillwind-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stillwind/plans/stillwind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stillwind-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stillwind/rules/stillwind-rules.yml
  title: ''
  type: Spectral
  url: rules/stillwind-rules.yml
- group: design
  href: https://artifacts.apis.io/stillwind/json-ld/stillwind-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stillwind-context.jsonld
- group: design
  href: https://artifacts.apis.io/stillwind/vocabulary/stillwind-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stillwind-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stillwind/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stillwind/data-model/stillwind-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stillwind-data-model.yml
- group: design
  href: https://artifacts.apis.io/stillwind/conventions/stillwind-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stillwind-conventions.yml
- group: design
  href: https://artifacts.apis.io/stillwind/lifecycle/stillwind-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stillwind-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stillwind/errors/stillwind-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stillwind-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stillwind/conformance/stillwind-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stillwind-conformance.yml
- group: other
  href: https://artifacts.apis.io/stillwind/overlays/stillwind-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stillwind-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/stillwind/llms/stillwind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stillwind-llms.txt
- group: other
  href: https://artifacts.apis.io/stillwind/hosts/stillwind-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stillwind-hosts.yml
- group: other
  href: https://artifacts.apis.io/stillwind/vendors/stillwind-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stillwind-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stillwind/authentication/stillwind-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stillwind-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stillwind/security/stillwind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stillwind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stillwind.ai
- group: company
  title: ''
  type: Blog
  url: https://stillwind.ai/blog
- group: start
  title: ''
  type: Login
  url: https://stillwind.ai/login/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://forms.stillwind.ai
- group: docs
  title: ''
  type: APIReference
  url: https://api.stillwind.ai/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stillwind.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stillwind.ai/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://stillwind.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://stillwind.ai/privacy
created: '2026-12-23'
description: Stillwind (operated by P2P Industries Inc., with Stillwind Labs GmbH in Zurich; backed by Y Combinator) is a PCB library service that builds KiCad and Altium footprints, symbols and STEP 3D models from manufacturer part numbers to each customer's written library standard, and runs Stillwind Search, a high-resolution electronic component search engine, and Stillwind Builder, a PCB design agent that assembles a validated BOM. Parts can be pulled through its API and MCP server.
json_schemas:
- name: ManufacturerResponseV0
  property_count: 2
  slug: stillwind-manufacturer-response-v0
- name: ManufacturersResponseV0
  property_count: 3
  slug: stillwind-manufacturers-response-v0
- name: PartReplacementFormV0
  property_count: 1
  slug: stillwind-part-replacement-form-v0
- name: PartResponseV0
  property_count: 2
  slug: stillwind-part-response-v0
- name: PartsResponseV0
  property_count: 3
  slug: stillwind-parts-response-v0
jsonld:
- class_count: 12
  name: Stillwind Context
  property_count: 14
  slug: stillwind-context
layout: provider
modified: '2026-12-23'
name: Stillwind
nav: Providers
network: true
overview: 'Stillwind publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: AI API and Basic API. Tagged areas include Company, Electronics, PCB Design, Electronic Components, and EDA.


  The Stillwind catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stillwind''s developer surface includes authentication, engineering blog, signup flow, API reference, and 23 more developer resources.'
plans:
- name: Stillwind Plans Pricing
  plan_count: 1
  slug: stillwind-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Stillwind Rate Limits
  slug: stillwind-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Stillwind API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: stillwind-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.17
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 22.7
    discoverability: 69.6
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stillwind Authentication
  slug: stillwind-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stillwind Domain Security
  slug: stillwind-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: stillwind-find-parts
  slug: stillwind-find-parts
  url: https://artifacts.apis.io/stillwind/skills/stillwind-find-parts.md
- name: stillwind-find-replacements
  slug: stillwind-find-replacements
  url: https://artifacts.apis.io/stillwind/skills/stillwind-find-replacements.md
slug: stillwind
tags:
- Company
- Electronics
- PCB Design
- Electronic Components
- EDA
- Search
- Artificial Intelligence
website: https://stillwind.ai
---
