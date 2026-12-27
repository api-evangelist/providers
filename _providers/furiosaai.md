---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: FuriosaAI Agentic Access
  operation_count: 9
  slug: furiosaai-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: Predict API for FuriosaAI inference services.
  name: Predict API
  slug: predict-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/furiosaai/agentic-access/furiosaai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/furiosaai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/furiosaai/rules/furiosaai-rules.yml
  title: ''
  type: Spectral
  url: rules/furiosaai-rules.yml
- group: design
  href: https://artifacts.apis.io/furiosaai/json-ld/furiosaai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/furiosaai-context.jsonld
- group: design
  href: https://artifacts.apis.io/furiosaai/vocabulary/furiosaai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/furiosaai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/furiosaai/data-model/furiosaai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/furiosaai-data-model.yml
- group: build
  href: https://artifacts.apis.io/furiosaai/cli/furiosaai-cli.yml
  title: ''
  type: CLI
  url: cli/furiosaai-cli.yml
- group: design
  href: https://artifacts.apis.io/furiosaai/errors/furiosaai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/furiosaai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/furiosaai/conformance/furiosaai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/furiosaai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/furiosaai/llms/furiosaai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/furiosaai-llms.txt
- group: other
  href: https://artifacts.apis.io/furiosaai/hosts/furiosaai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/furiosaai-hosts.yml
- group: other
  href: https://artifacts.apis.io/furiosaai/vendors/furiosaai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/furiosaai-vendors.yml
- group: build
  href: https://artifacts.apis.io/furiosaai/packages/furiosaai-packages.yml
  title: ''
  type: SDKs
  url: packages/furiosaai-packages.yml
- group: build
  href: https://artifacts.apis.io/furiosaai/packages/furiosaai-packages.yml
  title: ''
  type: Packages
  url: packages/furiosaai-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://furiosa.ai/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.furiosa.ai/
- group: auth
  href: https://artifacts.apis.io/furiosaai/security/furiosaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/furiosaai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://furiosa.ai
- group: docs
  title: ''
  type: Documentation
  url: https://developer.furiosa.ai/latest/en/
- group: company
  title: ''
  type: Blog
  url: https://furiosa.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/furiosa-ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://furiosa.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://furiosa.ai/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://furiosa.ai/signup
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/furiosa-ai/agent_skills
created: '2026-12-02'
description: FuriosaAI is an AI hardware startup building power‑efficient inference accelerators and AI‑native silicon. The company offers the Furiosa RNGD data‑center appliance, PCIe inference cards, and a software stack with OpenAI‑compatible APIs. It focuses on sustainable AI computing, partnering with major cloud and semiconductor firms, and provides developer tools, documentation, and a community forum for building and deploying large language models.
json_schemas:
- name: inference_request
  property_count: 4
  slug: furiosaai-inference-request
- name: inference_response
  property_count: 5
  slug: furiosaai-inference-response
- name: metadata_model_response
  property_count: 5
  slug: furiosaai-metadata-model-response
- name: metadata_server_response
  property_count: 3
  slug: furiosaai-metadata-server-response
jsonld:
- class_count: 15
  name: Furiosaai Context
  property_count: 17
  slug: furiosaai-context
layout: provider
modified: '2026-12-02'
name: FuriosaAI
nav: Providers
network: true
overview: 'FuriosaAI is listed with 1 API on the [APIs.io](https://apis.io/) network: Predict API. Tagged areas include Artificial Intelligence, Hardware, Inference, Accelerator, and Sustainable.


  The FuriosaAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FuriosaAI''s developer surface includes CLI, documentation, engineering blog, support, getting-started guide, and 19 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: FuriosaAI API Rules
  rule_count: 24
  severity_counts:
    error: 21
    hint: 0
    info: 2
    warn: 1
  slug: furiosaai-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 53.5
    developer_ergonomics: 59.8
    discoverability: 62.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/furiosaai/furiosaai-2026-12-08T211110.png
security:
- kind: domain-security
  name: FuriosaAI Domain Security
  slug: furiosaai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: furiosaai
tags:
- Artificial Intelligence
- Hardware
- Inference
- Accelerator
- Sustainable
website: https://furiosa.ai
---
