---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.vernerobotics.com
  baseurl_source: declared
  description: 'REST API for the Verne finetune platform: list base models, create a dataset, request presigned upload URLs for its files, finish the upload, start a finetune of the Verne base model on that dataset, '
  name: Verne Finetune API
  slug: verne-finetune-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/verne-robotics/rate-limits/verne-robotics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/verne-robotics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/verne-robotics/plans/verne-robotics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verne-robotics-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/verne-robotics/rules/verne-robotics-rules.yml
  title: ''
  type: Spectral
  url: rules/verne-robotics-rules.yml
- group: design
  href: https://artifacts.apis.io/verne-robotics/json-ld/verne-robotics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verne-robotics-context.jsonld
- group: design
  href: https://artifacts.apis.io/verne-robotics/vocabulary/verne-robotics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verne-robotics-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verne-robotics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/verne-robotics/data-model/verne-robotics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verne-robotics-data-model.yml
- group: design
  href: https://artifacts.apis.io/verne-robotics/conventions/verne-robotics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verne-robotics-conventions.yml
- group: auth
  href: https://artifacts.apis.io/verne-robotics/authentication/verne-robotics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verne-robotics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verne-robotics/scopes/verne-robotics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/verne-robotics-scopes.yml
- group: design
  href: https://artifacts.apis.io/verne-robotics/errors/verne-robotics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verne-robotics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verne-robotics/conformance/verne-robotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verne-robotics-conformance.yml
- group: other
  href: https://artifacts.apis.io/verne-robotics/hosts/verne-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/verne-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/verne-robotics/vendors/verne-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/verne-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/verne-robotics/security/verne-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verne-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vernerobotics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vernerobotics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vernerobotics.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vernerobotics.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.vernerobotics.com/billing
- group: operate
  title: ''
  type: Support
  url: https://docs.vernerobotics.com/help
- group: start
  title: ''
  type: SignUp
  url: https://app.vernerobotics.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.vernerobotics.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vernerobotics.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.vernerobotics.com/model-services-agreement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vernerobotics
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/Verne
- group: company
  title: ''
  type: Blog
  url: https://vernerobotics.com/research
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/vernerobotics/v0.5
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vernerobotics.com/privacy-policy.html
created: '2026-12-24'
description: 'Verne Robotics (Verne Labs, Inc.) builds physical AI for industrial work: Ardan, a two-armed workplace robot, and V0.5, an open-weight world action model that reads camera frames, robot state and a language instruction and outputs tool, gripper and base targets. Its finetune platform lets an organization upload LeRobot v3.0 demonstration datasets, train the Verne base model on them and download the resulting checkpoint, from the web app or through a REST API authenticated with scoped organization API keys.'
image: https://vernerobotics.com/images/ardan-og.jpg
json_schemas:
- name: GetFinetuneFinetunesIdCheckpointResponse
  property_count: 3
  slug: verne-robotics-get-finetune-finetunes-id-checkpoint-response
- name: PostFinetuneDatasetsIdUploadUrlsRequest
  property_count: 1
  slug: verne-robotics-post-finetune-datasets-id-upload-urls-request
- name: PostFinetuneDatasetsIdUploadUrlsResponse
  property_count: 2
  slug: verne-robotics-post-finetune-datasets-id-upload-urls-response
- name: PostFinetuneDatasetsRequest
  property_count: 1
  slug: verne-robotics-post-finetune-datasets-request
- name: PostFinetuneDatasetsResponse
  property_count: 12
  slug: verne-robotics-post-finetune-datasets-response
- name: PostFinetuneFinetunesRequest
  property_count: 4
  slug: verne-robotics-post-finetune-finetunes-request
jsonld:
- class_count: 7
  name: Verne Robotics Context
  property_count: 19
  slug: verne-robotics-context
layout: provider
modified: '2026-12-24'
name: Verne Robotics
nav: Providers
network: true
overview: 'Verne Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network: Verne Finetune API. Tagged areas include Company, Robotics, Physical AI, Machine Learning, and Model Fine-Tuning.


  The Verne Robotics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Verne Robotics'' developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, signup flow, and 23 more developer resources.'
plans:
- name: Verne Robotics Plans Pricing
  plan_count: 2
  slug: verne-robotics-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Verne Robotics Rate Limits
  slug: verne-robotics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Verne Robotics API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: verne-robotics-rules
scopes:
- name: Verne Robotics Scopes
  scope_count: 2
  slug: verne-robotics-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 17.9
      score: 30.5
      weight: 0.15
    base: 39.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.76
  coverage:
    artifact_dirs: 22
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 23.8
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
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Verne Robotics Authentication
  slug: verne-robotics-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Verne Robotics Domain Security
  slug: verne-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: verne-robotics-download-checkpoint
  slug: verne-robotics-download-checkpoint
  url: https://artifacts.apis.io/verne-robotics/skills/verne-robotics-download-checkpoint.md
- name: verne-robotics-finetune-create
  slug: verne-robotics-finetune-create
  url: https://artifacts.apis.io/verne-robotics/skills/verne-robotics-finetune-create.md
- name: verne-finetune-data
  slug: verne-robotics-verne-finetune-data
  url: https://artifacts.apis.io/verne-robotics/skills/verne-robotics-verne-finetune-data.md
slug: verne-robotics
tags:
- Company
- Robotics
- Physical AI
- Machine Learning
- Model Fine-Tuning
- Foundation Models
- Industrial Automation
website: https://vernerobotics.com/
---
