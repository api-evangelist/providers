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
  - rate-limits
  - security
  - sandbox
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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 8
  name: Dreamscale Labs Agentic Access
  operation_count: 159
  slug: dreamscale-labs-agentic-access
  summary_line: 159 operations · 103 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Checkpoints API from Dreamscale Labs, for checkpoints.
  name: Dreamscale Labs Checkpoints API
  slug: dreamscale-labs-checkpoints-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Data Sharing API from Dreamscale Labs, for data sharing.
  name: Dreamscale Labs Data Sharing API
  slug: dreamscale-labs-data-sharing-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Datasets API from Dreamscale Labs, for datasets.
  name: Dreamscale Labs Datasets API
  slug: dreamscale-labs-datasets-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Deployments API from Dreamscale Labs, for deployments.
  name: Dreamscale Labs Deployments API
  slug: dreamscale-labs-deployments-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Endpoints API from Dreamscale Labs, for endpoints.
  name: Dreamscale Labs Endpoints API
  slug: dreamscale-labs-endpoints-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Health API from Dreamscale Labs, for health.
  name: Dreamscale Labs Health API
  slug: dreamscale-labs-health-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Healthz API from Dreamscale Labs, for healthz.
  name: Dreamscale Labs Healthz API
  slug: dreamscale-labs-healthz-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Integrations API from Dreamscale Labs, for integrations.
  name: Dreamscale Labs Integrations API
  slug: dreamscale-labs-integrations-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Internal API from Dreamscale Labs, for internal.
  name: Dreamscale Labs Internal API
  slug: dreamscale-labs-internal-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The LIBERO inference API from Dreamscale Labs, for libero inference.
  name: Dreamscale Labs LIBERO inference API
  slug: dreamscale-labs-libero-inference-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Models API from Dreamscale Labs, for models.
  name: Dreamscale Labs Models API
  slug: dreamscale-labs-models-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Pools API from Dreamscale Labs, for pools.
  name: Dreamscale Labs Pools API
  slug: dreamscale-labs-pools-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Regions API from Dreamscale Labs, for regions.
  name: Dreamscale Labs Regions API
  slug: dreamscale-labs-regions-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Sessions API from Dreamscale Labs, for sessions.
  name: Dreamscale Labs Sessions API
  slug: dreamscale-labs-sessions-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Sim Runs API from Dreamscale Labs, for sim runs.
  name: Dreamscale Labs Sim Runs API
  slug: dreamscale-labs-sim-runs-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Sim Units API from Dreamscale Labs, for sim units.
  name: Dreamscale Labs Sim Units API
  slug: dreamscale-labs-sim-units-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Status API from Dreamscale Labs, for status.
  name: Dreamscale Labs Status API
  slug: dreamscale-labs-status-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Trainings API from Dreamscale Labs, for trainings.
  name: Dreamscale Labs Trainings API
  slug: dreamscale-labs-trainings-api
- baseURL: https://api.dreamscalelabs.com
  baseurl_source: declared
  description: The Uploads API from Dreamscale Labs, for uploads.
  name: Dreamscale Labs Uploads API
  slug: dreamscale-labs-uploads-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/dreamscale-labs/agentic-access/dreamscale-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dreamscale-labs-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/rules/dreamscale-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/dreamscale-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/json-ld/dreamscale-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dreamscale-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/vocabulary/dreamscale-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dreamscale-labs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/conformance/dreamscale-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dreamscale-labs-conformance.yml
- group: operate
  href: https://artifacts.apis.io/dreamscale-labs/rate-limits/dreamscale-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dreamscale-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dreamscale-labs/plans/dreamscale-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dreamscale-labs-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dreamscale-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/data-model/dreamscale-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dreamscale-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/dreamscale-labs/cli/dreamscale-labs-cli.yml
  title: ''
  type: CLI
  url: cli/dreamscale-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/conventions/dreamscale-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dreamscale-labs-conventions.yml
- group: start
  href: https://artifacts.apis.io/dreamscale-labs/sandbox/dreamscale-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dreamscale-labs-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/dreamscale-labs/authentication/dreamscale-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dreamscale-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/lifecycle/dreamscale-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dreamscale-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/errors/dreamscale-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dreamscale-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dreamscale-labs/errors/dreamscale-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dreamscale-labs-problem-types.yml
- group: other
  href: https://artifacts.apis.io/dreamscale-labs/overlays/dreamscale-labs-control-plane-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dreamscale-labs-control-plane-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dreamscale-labs/llms/dreamscale-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreamscale-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/dreamscale-labs/a2a/dreamscale-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dreamscale-labs-a2a.yml
- group: agent
  href: https://artifacts.apis.io/dreamscale-labs/well-known/dreamscale-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dreamscale-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/dreamscale-labs/hosts/dreamscale-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dreamscale-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/dreamscale-labs/integrations/dreamscale-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dreamscale-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dreamscale-labs/vendors/dreamscale-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dreamscale-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/dreamscale-labs/packages/dreamscale-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/dreamscale-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/dreamscale-labs/packages/dreamscale-labs-packages.yml
  title: ''
  type: Packages
  url: packages/dreamscale-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/dreamscale-labs/security/dreamscale-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamscale-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dreamscalelabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dreamscalelabs.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dreamscalelabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dreamscalelabs.com/reference/cli
- group: docs
  title: ''
  type: SDKReference
  url: https://docs.dreamscalelabs.com/reference/sdk
- group: operate
  title: ''
  type: Support
  url: https://docs.dreamscalelabs.com/troubleshooting
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.dreamscalelabs.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.dreamscalelabs.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.dreamscalelabs.com
- group: start
  title: ''
  type: Login
  url: https://app.dreamscalelabs.com/signin
- group: operate
  title: ''
  type: Contact
  url: https://cal.com/team/dreamscale-labs/demo
- group: other
  title: ''
  type: Email
  url: mailto:founders@dreamscalelabs.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dreamscalelabs.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dreamscalelabs.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/109885685/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/dreamscalelabs
created: '2026-12-15'
description: 'Dreamscale Labs, Inc. (Dreamscale) is a Y Combinator-backed company building "the real-time cloud for physical AI": fast, reliable and private GPU infrastructure for robot training and inference. Developers fine-tune open-weight robot foundation models (such as pi0.5, FLUX 3 Action, MolmoAct2 and Verne V0.5) on their own datasets, deploy their own or off-the-shelf models, and connect robots to cloud inference through the Dreamscale CLI (`dreamscale run <robot>`) or the Python SDK (`dreamscale.connect(model)`). Inference is billed per robot-hour and training per GPU-hour.'
image: https://www.dreamscalelabs.com/assets/social/og-image.png
json_schemas:
- name: CreateCheckpointBody
  property_count: 18
  slug: dreamscale-labs-create-checkpoint-body
- name: CreateSessionBody
  property_count: 21
  slug: dreamscale-labs-create-session-body
- name: InternalCreateCheckpointBody
  property_count: 19
  slug: dreamscale-labs-internal-create-checkpoint-body
- name: InternalCreateSessionBody
  property_count: 12
  slug: dreamscale-labs-internal-create-session-body
- name: InternalUpdateDeploymentBody
  property_count: 11
  slug: dreamscale-labs-internal-update-deployment-body
- name: UpdateDeploymentBody
  property_count: 10
  slug: dreamscale-labs-update-deployment-body
jsonld:
- class_count: 39
  name: Dreamscale Labs Context
  property_count: 118
  slug: dreamscale-labs-context
layout: provider
modified: '2026-12-15'
name: Dreamscale Labs
nav: Providers
network: true
overview: 'Dreamscale Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Checkpoints API, Data Sharing API, Datasets API, and 16 more. Tagged areas include Company, Robotics, Physical AI, Machine Learning, and Model Training.


  The Dreamscale Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dreamscale Labs'' developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, API reference, support, and 35 more developer resources.'
plans:
- name: Dreamscale Labs Plans Pricing
  plan_count: 1
  slug: dreamscale-labs-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Dreamscale Labs Rate Limits
  slug: dreamscale-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Dreamscale Labs API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: dreamscale-labs-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 17.9
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.74
  coverage:
    artifact_dirs: 31
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.7
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dreamscale Labs Authentication
  slug: dreamscale-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dreamscale Labs Domain Security
  slug: dreamscale-labs-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: dreamscale-labs-deploy-checkpoint
  slug: dreamscale-labs-deploy-checkpoint
  url: https://artifacts.apis.io/dreamscale-labs/skills/dreamscale-labs-deploy-checkpoint.md
- name: dreamscale-labs-fine-tune-model
  slug: dreamscale-labs-fine-tune-model
  url: https://artifacts.apis.io/dreamscale-labs/skills/dreamscale-labs-fine-tune-model.md
- name: dreamscale-labs-robot-session
  slug: dreamscale-labs-robot-session
  url: https://artifacts.apis.io/dreamscale-labs/skills/dreamscale-labs-robot-session.md
- name: dreamscale-labs-run-simulation
  slug: dreamscale-labs-run-simulation
  url: https://artifacts.apis.io/dreamscale-labs/skills/dreamscale-labs-run-simulation.md
slug: dreamscale-labs
tags:
- Company
- Robotics
- Physical AI
- Machine Learning
- Model Training
- Inference
- GPU Cloud
- Foundation Models
website: https://www.dreamscalelabs.com/
---
