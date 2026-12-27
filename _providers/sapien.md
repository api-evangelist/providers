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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Sapien Agentic Access
  operation_count: 22
  slug: sapien-agentic-access
  summary_line: 22 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sapien-poq.up.railway.app/developer/v1
  baseurl_source: declared
  description: The Datapoints API from Sapien — 1 operation(s) for datapoints.
  name: Sapien Datapoints API
  slug: sapien-datapoints-api
- baseURL: https://sapien-poq.up.railway.app/developer/v1
  baseurl_source: declared
  description: The Projects API from Sapien — 2 operation(s) for projects.
  name: Sapien Projects API
  slug: sapien-projects-api
- baseURL: https://sapien-poq.up.railway.app/developer/v1
  baseurl_source: declared
  description: The System API from Sapien — 1 operation(s) for system.
  name: Sapien System API
  slug: sapien-system-api
- baseURL: https://sapien-poq.up.railway.app/developer/v1
  baseurl_source: declared
  description: The Upload Sessions API from Sapien — 6 operation(s) for upload sessions.
  name: Sapien Upload Sessions API
  slug: sapien-upload-sessions-api
- baseURL: https://sapien-poq.up.railway.app/developer/v1
  baseurl_source: declared
  description: The Validators API from Sapien — 9 operation(s) for validators.
  name: Sapien Validators API
  slug: sapien-validators-api
artifact_total: 18
collections:
- collection_type: open
  name: Sapien Developer Datapoints API
  slug: open-sapien-datapoints-api
- collection_type: open
  name: Sapien Developer Datapoints Projects API
  slug: open-sapien-projects-api
- collection_type: open
  name: Sapien Developer Datapoints System API
  slug: open-sapien-system-api
- collection_type: open
  name: Sapien Developer Datapoints Upload Sessions API
  slug: open-sapien-upload-sessions-api
- collection_type: open
  name: Sapien Developer Datapoints Validators API
  slug: open-sapien-validators-api
common:
- group: auth
  href: https://artifacts.apis.io/sapien/security/sapien-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapien-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sapien/agentic-access/sapien-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sapien-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sapien/authentication/sapien-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sapien-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sapien/mcp/sapien-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sapien-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sapien/llms/sapien-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sapien-llms.txt
- group: design
  href: https://artifacts.apis.io/sapien/conventions/sapien-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sapien-conventions.yml
- group: design
  href: https://artifacts.apis.io/sapien/conventions/sapien-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sapien-conventions.yml
- group: design
  href: https://artifacts.apis.io/sapien/errors/sapien-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sapien-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sapien/conformance/sapien-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sapien-conformance.yml
- group: design
  href: https://artifacts.apis.io/sapien/lifecycle/sapien-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sapien-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sapien/data-model/sapien-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sapien-data-model.yml
- group: other
  href: https://artifacts.apis.io/sapien/overlays/sapien-poq-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sapien-poq-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sapien/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sapien.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sapien.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sapien.io/start/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sapien-io
- group: company
  title: ''
  type: Blog
  url: https://www.sapien.io/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.sapien.io/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://www.sapien.io/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sapien.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sapien.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.sapien.io
- group: commercial
  href: https://artifacts.apis.io/sapien/terms/sapien-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sapien-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sapien/privacy/sapien-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sapien-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sapien-io/artc-skills
created: '2026-07-17'
description: Sapien is the company behind Proof of Quality (PoQ), an open protocol and consensus/attestation system for verifiable quality signals on AI data and subjective expert outputs. A panel of independent, collateral-backed validators reviews each item against a customer-defined rubric (a poq.toml spec), consensus collapses their scores into one rating per datapoint, and the result is sealed as a permanent onchain attestation (a PoQ Report) — while the underlying data never leaves the customer's systems. Use cases span training-data labeling, fine-tuning and evaluation gates, audit/compliance review, and production safety verification. Sapien ships a live Developer API (/developer/v1) and an MCP server, both authenticated with poq_live_ API keys, and runs on Base Mainnet with a $SAPIEN staking/slashing token. Backed by General Catalyst.
image: https://docs.sapien.io/favicon.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at sapien-poq.up.railway.app over HTTP; 27 tools listed.
  name: Sapien MCP Server
  slug: sapien-poq
modified: '2026-07-21'
name: Sapien
nav: Providers
network: true
overview: 'Sapien publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Datapoints API, Projects API, System API, and 2 more. Tagged areas include Company, Artificial Intelligence, Data Quality, Data Labeling, and Machine Learning.


  The Sapien catalog on APIs.io includes 1 Spectral governance ruleset.


  Sapien''s developer surface includes authentication, documentation, getting-started guide, engineering blog, signup flow, and 21 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Sapien API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 7
  slug: sapien-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 42.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.76
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 62.1
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sapien/sapien-2026-09-02T154409.png
security:
- kind: authentication
  name: Sapien Authentication
  slug: sapien-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sapien Domain Security
  slug: sapien-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Invite and assign validators to a project
  slug: sapien-assign-validators
  url: https://artifacts.apis.io/sapien/skills/sapien-assign-validators.md
- name: Create a PoQ project and upload data
  slug: sapien-create-project-and-upload
  url: https://artifacts.apis.io/sapien/skills/sapien-create-project-and-upload.md
- name: Retrieve consensus outcomes and issue a PoQ Report
  slug: sapien-retrieve-consensus-and-report
  url: https://artifacts.apis.io/sapien/skills/sapien-retrieve-consensus-and-report.md
slug: sapien
tags:
- Company
- Artificial Intelligence
- Data Quality
- Data Labeling
- Machine Learning
- Human-in-the-loop
- Attestation
- Blockchain
- Consensus
- MCP
website: https://www.sapien.io
---
