---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    cli: full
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
  score: 26.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Evaluate a robot policy on SE3 Labs stations. The customer opens one bidirectional gRPC stream per job (se3labs.eval.v1.PolicySession/Run) to a relay that queues the job, splits it by task across the '
  name: SE3 Labs Evaluation API
  slug: se3-labs-evaluation-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/se3-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/se3-labs/cli/se3-labs-cli.yml
  title: ''
  type: CLI
  url: cli/se3-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/se3-labs/conventions/se3-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/se3-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/se3-labs/authentication/se3-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/se3-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/se3-labs/lifecycle/se3-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/se3-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/se3-labs/errors/se3-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/se3-labs-error-codes.yml
- group: other
  href: https://artifacts.apis.io/se3-labs/hosts/se3-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/se3-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/se3-labs/integrations/se3-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/se3-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/se3-labs/vendors/se3-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/se3-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/se3-labs/security/se3-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/se3-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://se3labs.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.se3labs.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.se3labs.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.se3labs.ai/docs/api/sdk/api/
- group: company
  title: ''
  type: Blog
  url: https://se3labs.ai/blog/
- group: start
  title: ''
  type: Login
  url: https://portal.se3labs.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://se3labs.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://se3labs.ai/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/se3labs/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://se3labs.ai/privacy/
created: '2026-12-23'
description: 'SE3 Labs provides real-world reinforcement learning environments for physical AI: policy evaluation on a distributed fleet of standardized robot workcells, operator interventions that turn failures into correction trajectories, and annotated training datasets built from robot rollouts. Developers use the se3labs Python SDK and CLI to sign in, submit a robot policy for evaluation through SE3''s relay over a published gRPC contract, poll job status and read per-episode verdicts; a small HTTP API at api.se3labs.ai serves account information.'
image: https://se3labs.ai/opengraph-image.png?opengraph-image.0x09ok41-9seq.png
layout: provider
modified: '2026-12-23'
name: SE3 Labs
nav: Providers
network: true
overview: 'SE3 Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Physical AI, Reinforcement Learning, Policy Evaluation, and Training Data.


  SE3 Labs'' developer surface includes CLI, authentication, documentation, getting-started guide, API reference, engineering blog, and 14 more developer resources.'
plans:
- name: SE3 Labs Plans Pricing
  plan_count: 0
  slug: se3-labs-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: SE3 Labs Rate Limits
  slug: se3-labs-rate-limits
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 32.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 65.1
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SE3 Labs Authentication
  slug: se3-labs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SE3 Labs Domain Security
  slug: se3-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: act-harness
  slug: se3-labs-act-harness
  url: https://artifacts.apis.io/se3-labs/skills/se3-labs-act-harness.md
slug: se3-labs
tags:
- Robotics
- Physical AI
- Reinforcement Learning
- Policy Evaluation
- Training Data
- Data Infrastructure
- gRPC
- Python SDK
website: https://se3labs.ai
---
