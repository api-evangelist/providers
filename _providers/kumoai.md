---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Automate and schedule predictive query training and batch predictions. Retrain a predictive query (re-ingesting data from the source), trigger recurring batch predictions, monitor job status and evalu
  name: Kumo REST API
  slug: kumoai-rest-api
- description: Open-source Model Context Protocol server that empowers AI assistants with KumoRFM. Builds, manages, and visualizes relational graphs directly from CSV or Parquet files, converts natural language into
  name: KumoRFM MCP Server
  slug: kumoai-rfm-mcp
artifact_total: 10
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kumo-ai/kumo-rfm-mcp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/kumo-ai/kumo-rfm-mcp/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/kumo-ai/kumo-rfm-mcp/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://kumo.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nvidia.com/sdgm/rfm/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nvidia.com/sdgm/rfm/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nvidia.com/sdgm/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nvidia.com/sdgm/quick-start/rfm
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/kumoaibuilders/shared_invite/zt-2z9uih3lf-fPM1z2ACZg~oS3ObmiQLKQ
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kumo-ai
- group: start
  title: ''
  type: SignUp
  url: https://kumorfm.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.nvidia.com/sdgm/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://docs.nvidia.com/sdgm/security-and-governance
- group: auth
  title: ''
  type: Compliance
  url: https://docs.nvidia.com/sdgm/security-and-governance
- group: auth
  href: https://artifacts.apis.io/kumoai/security/kumoai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kumoai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kumoai/security/kumoai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kumoai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kumoai/security/kumoai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kumoai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kumoai/authentication/kumoai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kumoai-authentication.yml
- group: design
  href: https://artifacts.apis.io/kumoai/conventions/kumoai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kumoai-conventions.yml
- group: design
  href: https://artifacts.apis.io/kumoai/errors/kumoai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kumoai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/kumoai/rate-limits/kumoai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kumoai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/kumoai/lifecycle/kumoai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kumoai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kumoai/changelog/kumoai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kumoai-changelog.yml
- group: build
  href: https://artifacts.apis.io/kumoai/packages/kumoai-packages.yml
  title: ''
  type: Packages
  url: packages/kumoai-packages.yml
- group: build
  href: https://artifacts.apis.io/kumoai/packages/kumoai-packages.yml
  title: ''
  type: SDKs
  url: packages/kumoai-packages.yml
- group: agent
  href: https://artifacts.apis.io/kumoai/mcp/kumoai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kumoai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kumoai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kumoai/llms/kumoai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kumoai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kumoai/well-known/kumoai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kumoai-well-known.yml
- group: design
  href: https://artifacts.apis.io/kumoai/conformance/kumoai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kumoai-conformance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kumo-ai/kumo-skills-catalog
created: '2026-07-17'
description: Kumo.AI builds predictive AI for relational data. Its flagship model, KumoRFM, is a pre-trained Relational Foundation Model that generates training-free predictions over multi-table data by interpreting a data warehouse as a temporal heterogeneous graph, queried through a SQL-like Predictive Query Language (PQL). Kumo exposes this through a Python SDK (kumoai), a REST API for automating retraining and batch predictions, an open-source Model Context Protocol server (kumo-rfm-mcp) for agentic workflows, and a published Agent Skills catalog. It ships as SaaS, VPC/BYOC, a Snowflake Native Application, and a Databricks Native Application. Kumo product documentation is now hosted by NVIDIA under Structured Data and Graph Models.
image: https://avatars.githubusercontent.com/u/83320328?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at kumo-sdk-public.s3.us-west-2.amazonaws.com.
  name: Kumo.AI MCP Server
  slug: kumoai-mcp-yml
modified: '2026-07-19'
name: Kumo.AI
nav: Providers
network: true
overview: 'Kumo.AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Predictive Analytics, and Graph Neural Networks.


  Kumo.AI''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, authentication, changelog, and 24 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 4
  name: Kumo.AI Rate Limits
  slug: kumoai-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 17.9
      score: 22.9
      weight: 0.15
    - against: base
      contribution: -0.41
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 29.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 47.6
  open_source:
    applies: true
    score: 25.0
  previous_composite: 29.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kumoai/kumoai-2026-07-25T224329.png
security:
- kind: authentication
  name: Kumo.AI Authentication
  slug: kumoai-authentication
  summary_line: apiKey/snowflakeCredentials/http · 4 schemes
- kind: domain-security
  name: Kumo.AI Domain Security
  slug: kumoai-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kumo.AI Vulnerability Disclosure
  slug: kumoai-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Kumo.AI Trust Center
  slug: kumoai-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: kumo-rfm-agent
  slug: kumoai-kumo-rfm-agent
  url: https://artifacts.apis.io/kumoai/skills/kumoai-kumo-rfm-agent.md
- name: kumo-tuning-agent
  slug: kumoai-kumo-tuning-agent
  url: https://artifacts.apis.io/kumoai/skills/kumoai-kumo-tuning-agent.md
slug: kumoai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Predictive Analytics
- Graph Neural Networks
- Foundation Models
- Data Warehouse
- MCP
- Agents
- Relational Data
website: https://kumo.ai
---
