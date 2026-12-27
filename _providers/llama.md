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
  - '{''url'': ''https://www.llama.com/'', ''status'': 301, ''note'': ''declared website redirects to https://developer.meta.com/ai/ — a different registrable domain (llama.com -> meta.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Meta's hosted REST API providing access to Llama large language models for chat completions, text generation, and embeddings. Authentication is via API key issued through llama.developer.meta.com.
  name: Llama API
  slug: llama-api
- description: Open-weight Llama model family available for direct download and self-hosted inference, distributed under Meta's Llama Community License.
  name: Llama Models (open weights)
  slug: llama-models
- description: Open-source framework standardizing the building blocks for Llama-based generative AI applications, including inference, safety, agents, and evaluation, with REST and SDK access across multiple provid
  name: Llama Stack
  slug: llama-stack
- description: Open-source project providing tools and evaluations for assessing and improving the safety and security of generative AI models, including Llama Guard and CyberSecEval.
  name: PurpleLlama
  slug: purple-llama
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/llama/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/llama/changelog/llama-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/llama-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.meta.ai/legal/terms-of-service
- group: design
  href: https://artifacts.apis.io/llama/rules/llama-rules.yml
  title: ''
  type: Spectral
  url: rules/llama-rules.yml
- group: design
  href: https://artifacts.apis.io/llama/json-ld/llama-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/llama-context.jsonld
- group: design
  href: https://artifacts.apis.io/llama/vocabulary/llama-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llama-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/llama/data-model/llama-data-model.yml
  title: ''
  type: DataModel
  url: data-model/llama-data-model.yml
- group: auth
  href: https://artifacts.apis.io/llama/authentication/llama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llama-authentication.yml
- group: design
  href: https://artifacts.apis.io/llama/conformance/llama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/llama-conformance.yml
- group: agent
  href: https://artifacts.apis.io/llama/llms/llama-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llama-llms.txt
- group: other
  href: https://artifacts.apis.io/llama/hosts/llama-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llama-hosts.yml
- group: build
  href: https://artifacts.apis.io/llama/integrations/llama-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/llama-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/llama/vendors/llama-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llama-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://dev.meta.ai/status
- group: commercial
  title: ''
  type: Pricing
  url: https://dev.meta.ai/docs/pricing-rate-limits
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.meta.ai/docs/muse-code/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.meta.ai/docs/quickstart
- group: commercial
  href: https://artifacts.apis.io/llama/plans/llama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/llama-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/llama/rate-limits/llama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/llama-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/llama/finops/llama-finops.yml
  title: ''
  type: FinOps
  url: finops/llama-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dev.meta.ai/resources/blog
- group: auth
  href: https://artifacts.apis.io/llama/security/llama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llama-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dev.meta.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://llama.developer.meta.com/docs/overview/
- group: start
  title: ''
  type: Portal
  url: https://llama.developer.meta.com/
- group: docs
  title: ''
  type: Reference
  url: https://ai.meta.com/llama/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meta-llama
- group: commercial
  title: ''
  type: License
  url: https://www.llama.com/llama3/license/
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.llama.com/llama3/use-policy/
- group: commercial
  href: https://artifacts.apis.io/llama/terms/llama-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/llama-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/llama/data-license/llama-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/llama-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing documented API hosts.
  evidence:
  - status: 404
    url: https://api.llama.com/openapi.json
  - status: 200
    url: https://dev.meta.ai/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-15'
description: Llama is Meta's family of open-weight large language models that power a range of generative AI applications. The models are offered both as downloadable weights for self‑hosting and through a hosted API that supports chat completions, text generation, embeddings, and tool use. The broader ecosystem includes the open‑source llama‑models repository, the Llama Stack framework for building AI services, and the PurpleLlama safety toolkit. Meta provides documentation, pricing, and support via the developer portal at https://llama.developer.meta.com, and the platform is positioned for both research and commercial use across industries.
finops:
- has_sources: false
  method: generated
  name: Llama Finops
  primary_unit: request
  service_category: API
  slug: llama-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/llama.png
jsonld:
- class_count: 20
  name: Llama Context
  property_count: 29
  slug: llama-context
layout: provider
modified: '2026-10-06'
name: Llama
nav: Providers
network: true
overview: 'Llama is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LLM, Machine Learning, Meta, and Open Source.


  The Llama catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Llama''s developer surface includes changelog, authentication, pricing, getting-started guide, engineering blog, documentation, developer portal, and 24 more developer resources.'
plans:
- name: Llama Plans Pricing
  plan_count: 3
  slug: llama-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Llama Rate Limits
  slug: llama-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Llama API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: llama-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 17.9
      score: 15.0
      weight: 0.15
    base: 33.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.5
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 19.4
    developer_ergonomics: 41.3
    discoverability: 69.6
    operational_transparency: 40.5
  previous_composite: 33.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/llama/llama-2026-06-20T184621.png
security:
- kind: authentication
  name: Llama Authentication
  slug: llama-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Llama Domain Security
  slug: llama-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: llama-files-upload-and-manage
  slug: llama-files-upload-and-manage
  url: https://artifacts.apis.io/llama/skills/llama-files-upload-and-manage.md
- name: llama-images-generate-and-edit
  slug: llama-images-generate-and-edit
  url: https://artifacts.apis.io/llama/skills/llama-images-generate-and-edit.md
slug: llama
tags:
- Artificial Intelligence
- LLM
- Machine Learning
- Meta
- Open Source
- Natural Language Processing
- Foundation Models
website: https://dev.meta.ai/
---
