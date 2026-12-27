---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    mcp_server: documented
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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.boltz.bio
  baseurl_source: declared
  description: The Admin API from Boltz — 7 operation(s) for admin.
  name: Boltz Admin API
  phrasing_intents:
  - id: adminWorkspacesNew
    intent: Create a compute workspace
    question: How do I create a new workspace for a customer?
  - id: adminWorkspacesList
    intent: List compute workspaces
    question: Which compute workspaces exist in Boltz Compute?
  - id: adminWorkspacesGet
    intent: Get a compute workspace
    question: What are the details of one compute workspace?
  - id: adminWorkspacesUpdate
    intent: Update a compute workspace
    question: Can I rename or edit a workspace?
  - id: adminWorkspacesArchive
    intent: Archive a compute workspace
    question: How do I archive a workspace I no longer need?
  - id: adminWorkspacesGetSpendingLimit
    intent: Get a workspace's spending limit
    question: What is the compute spending limit on a workspace?
  - id: adminWorkspacesSetSpendingLimit
    intent: Set a workspace's spending limit
    question: How do I cap how much a workspace spends?
  - id: adminAPIKeysNew
    intent: Create an API key
    question: How do I create a new API key for a customer?
  phrasing_ops: 11
  slug: boltz-admin-api
- baseURL: https://api.boltz.bio
  baseurl_source: declared
  description: The Auth API from Boltz — 1 operation(s) for auth.
  name: Boltz Auth API
  phrasing_intents:
  - id: authMe
    intent: Get the authenticated user
    question: Which Boltz Compute identity am I authenticated as?
  phrasing_ops: 1
  slug: boltz-auth-api
- baseURL: https://api.boltz.bio
  baseurl_source: declared
  conformant_ops: 0
  description: The CLI API from Boltz — 1 operation(s) for cli.
  name: Boltz CLI API
  phrasing_intents:
  - id: cliVersion
    intent: Get the minimum supported CLI version
    question: What is the minimum Boltz CLI version I need to run compute jobs?
  phrasing_ops: 1
  slug: boltz-cli-api
- baseURL: https://api.boltz.bio
  baseurl_source: declared
  description: The Predictions API from Boltz — 8 operation(s) for predictions.
  name: Boltz Predictions API
  phrasing_intents:
  - id: predictionsStructureAndBindingGet
    intent: Get a structure and binding prediction
    question: How do I check the predicted binding affinity of a protein-ligand pair?
  - id: predictionsStructureAndBindingList
    intent: List structure and binding predictions
    question: Which protein-ligand binding predictions have I run?
  - id: predictionsStructureAndBindingStart
    intent: Start a structure and binding prediction
    question: How do I predict how a drug candidate binds to a protein?
  - id: predictionsStructureAndBindingDeleteData
    intent: Delete data for a structure and binding prediction
    question: Can I delete the data behind a binding prediction?
  - id: predictionsStructureAndBindingEstimateCost
    intent: Estimate cost of a structure and binding prediction
    question: How much will a structure and binding prediction cost?
  - id: predictionsAdmeGet
    intent: Get an ADME prediction
    question: How do I check the predicted ADME properties of a drug candidate?
  - id: predictionsAdmeList
    intent: List ADME predictions
    question: Which ADME predictions have I run?
  - id: predictionsAdmeStart
    intent: Start an ADME prediction
    question: How do I predict the ADME properties of a new drug candidate?
  phrasing_ops: 10
  slug: boltz-predictions-api
- baseURL: https://api.boltz.bio
  baseurl_source: declared
  description: The Protein API from Boltz — 15 operation(s) for protein.
  name: Boltz Protein API
  phrasing_intents:
  - id: proteinDesignGet
    intent: Get a protein design job
    question: Has my protein design job finished?
  - id: proteinDesignList
    intent: List protein design jobs
    question: Which protein design jobs have I started?
  - id: proteinDesignStart
    intent: Start a protein design job
    question: How do I start a new protein design job?
  - id: proteinDesignDeleteData
    intent: Delete data for a protein design job
    question: Can I clear the data from a finished protein design job?
  - id: proteinDesignEstimateCost
    intent: Estimate the cost of a protein design job
    question: How much will a de novo protein design compute job cost before I start it?
  - id: proteinDesignListCuratedSpecifications
    intent: List curated protein design specs
    question: What curated protein design specifications are available?
  - id: proteinDesignListResults
    intent: List results of a protein design job
    question: What results came back from my protein design job?
  - id: proteinDesignResume
    intent: Resume a protein design job
    question: Can I restart a protein design job that was paused?
  phrasing_ops: 17
  slug: boltz-protein-api
- baseURL: https://api.boltz.bio
  baseurl_source: declared
  description: The Share Links API from Boltz — 4 operation(s) for share links.
  name: Boltz Share Links API
  phrasing_intents:
  - id: shareLinksNew
    intent: Create a share link for a compute job
    question: How do I share a Boltz compute job with someone?
  - id: shareLinksGet
    intent: Get a share link
    question: What are the details of a share link I created?
  - id: shareLinksArchive
    intent: Archive a share link
    question: How do I retire a share link I no longer need?
  - id: shareLinksListPipelineResults
    intent: List results shared through a link
    question: How do I see the results of a shared pipeline?
  phrasing_ops: 4
  slug: boltz-share-links-api
- baseURL: https://api.boltz.bio
  baseurl_source: declared
  description: The Small Molecule API from Boltz — 14 operation(s) for small molecule.
  name: Boltz Small Molecule API
  phrasing_intents:
  - id: smallMoleculeDesignGet
    intent: Get a small-molecule design job
    question: Has my small-molecule design job finished?
  - id: smallMoleculeDesignList
    intent: List small-molecule design jobs
    question: Which small-molecule design jobs have I started?
  - id: smallMoleculeDesignStart
    intent: Start a small-molecule design job
    question: How do I generate a new small-molecule design?
  - id: smallMoleculeDesignDeleteData
    intent: Delete data for a design job
    question: Can I wipe all data from a finished design job?
  - id: smallMoleculeDesignEstimateCost
    intent: Estimate cost of a design job
    question: How much will a small-molecule design job cost?
  - id: smallMoleculeDesignListResults
    intent: List results of a design job
    question: What molecules did my design job produce?
  - id: smallMoleculeDesignResume
    intent: Resume a design job
    question: Can I restart a small-molecule design job that was paused?
  - id: smallMoleculeDesignStop
    intent: Stop a design job
    question: How do I cancel a small-molecule design job?
  phrasing_ops: 16
  slug: boltz-small-molecule-api
artifact_total: 20
collections:
- collection_type: open
  name: Boltz Compute Admin API
  slug: open-boltz-admin-api
- collection_type: open
  name: Boltz Compute Admin Auth API
  slug: open-boltz-auth-api
- collection_type: open
  name: Boltz Compute Admin CLI API
  slug: open-boltz-cli-api
- collection_type: open
  name: Boltz Compute Admin Predictions API
  slug: open-boltz-predictions-api
- collection_type: open
  name: Boltz Compute Admin Protein API
  slug: open-boltz-protein-api
- collection_type: open
  name: Boltz Compute Admin Share Links API
  slug: open-boltz-share-links-api
- collection_type: open
  name: Boltz Compute Admin Small Molecule API
  slug: open-boltz-small-molecule-api
common:
- group: commercial
  href: https://artifacts.apis.io/boltz/plans/boltz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boltz-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/boltz/capabilities/boltz-capability-edges.yml
  title: Boltz Business Capability Map
  type: CapabilityMap
  url: capabilities/boltz-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://boltz.bio
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.boltz.bio
- group: docs
  title: ''
  type: Documentation
  url: https://docs.boltz.bio
- group: docs
  title: ''
  type: APIReference
  url: https://api.boltz.bio/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.boltz.bio/user-guide/introduction/Quickstart.md
- group: docs
  href: https://artifacts.apis.io/boltz/openapi/_original/boltz-compute.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/boltz-compute.yml
- group: auth
  href: https://artifacts.apis.io/boltz/authentication/boltz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boltz-authentication.yml
- group: build
  href: https://artifacts.apis.io/boltz/packages/boltz-packages.yml
  title: ''
  type: Packages
  url: packages/boltz-packages.yml
- group: build
  href: https://artifacts.apis.io/boltz/packages/boltz-packages.yml
  title: ''
  type: SDKs
  url: packages/boltz-packages.yml
- group: build
  href: https://artifacts.apis.io/boltz/cli/boltz-cli.yml
  title: ''
  type: CLI
  url: cli/boltz-cli.yml
- group: agent
  href: https://artifacts.apis.io/boltz/mcp/boltz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/boltz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/boltz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/boltz/llms/boltz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boltz-llms.txt
- group: design
  href: https://artifacts.apis.io/boltz/conventions/boltz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boltz-conventions.yml
- group: design
  href: https://artifacts.apis.io/boltz/data-model/boltz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/boltz-data-model.yml
- group: design
  href: https://artifacts.apis.io/boltz/errors/boltz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boltz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boltz/conformance/boltz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boltz-conformance.yml
- group: design
  href: https://artifacts.apis.io/boltz/lifecycle/boltz-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boltz-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.boltz.bio
- group: operate
  href: https://artifacts.apis.io/boltz/changelog/boltz-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/boltz-changelog.yml
- group: start
  href: https://artifacts.apis.io/boltz/sandbox/boltz-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/boltz-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/boltz/security/boltz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boltz-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://boltz.bio/pricing
- group: company
  title: ''
  type: Blog
  url: https://boltz.bio/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/boltz-bio
- group: start
  title: ''
  type: SignUp
  url: https://lab.boltz.bio
- group: operate
  title: ''
  type: Support
  url: https://boltz.bio/join-slack
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.boltz.bio/terms-of-service/terms-of-service.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.boltz.bio/privacy-policy/privacy-policy.md
- group: commercial
  href: https://artifacts.apis.io/boltz/terms/boltz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boltz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boltz/privacy/boltz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boltz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boltz/eligibility/boltz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boltz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boltz/ai-preferences/boltz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boltz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boltz/data-license/boltz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boltz-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/boltz-bio/boltz-api-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/boltz-bio/boltz-mcpb
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/boltz-bio/boltz-gemini-cli
created: '2026-07-17'
description: Boltz (Boltz PBC) is a public-benefit AI research company building open-source and proprietary foundation models for biomolecular structure prediction, binding-affinity estimation, and generative protein and small-molecule design. Its open-source models (Boltz-1, Boltz-2, BoltzGen, all MIT-licensed) are used by 100,000+ scientists across pharma and biotech, and its commercial platform, Boltz Lab, pairs those models with managed compute and collaborative interfaces. The Boltz Compute API exposes these capabilities as asynchronous jobs - structure & binding prediction, ADME prediction, and small-molecule / protein design and library screening - with official Python, TypeScript, and Go SDKs, a CLI, and an MCP server for agentic drug-discovery workflows. Backed by a $28M seed round led by Amplify Partners, a16z, and Zetta Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Boltz Finops
  primary_unit: crop size 0–256
  service_category: ''
  slug: boltz-finops
  template: false
image: https://boltz.bio/android-chrome-512x512.png
layout: provider
mcp_servers:
- description: Official Boltz MCP server, distributed as an MCP Bundle (.mcpb) named "boltz". Wraps the Boltz Compute API so agents can estimate/run structure & binding predictions, small-molecule and protein design
  name: Boltz MCP Server
  slug: boltz
modified: '2026-07-18'
name: Boltz
nav: Providers
network: true
overview: 'Boltz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Admin API, Auth API, CLI API, and 4 more. Tagged areas include Company, Digital Biology, Drug Discovery, Artificial Intelligence, and Machine Learning.


  The Boltz catalog on APIs.io includes 1 Spectral governance ruleset.


  Boltz''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, sandbox, and 32 more developer resources.'
plans:
- name: Boltz Plans Pricing
  plan_count: 13
  slug: boltz-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Boltz API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: boltz-rules
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.96
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 86.0
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 56.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/boltz/boltz-2026-07-25T203543.png
security:
- kind: authentication
  name: Boltz Authentication
  slug: boltz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Boltz Domain Security
  slug: boltz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boltz
tags:
- Company
- Digital Biology
- Drug Discovery
- Artificial Intelligence
- Machine Learning
- Protein Design
- Structure Prediction
- Life Sciences
- Compute
website: https://boltz.bio
---
