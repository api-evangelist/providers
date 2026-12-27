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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 71.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 3
  name: Tamarind Bio Agentic Access
  operation_count: 98
  slug: tamarind-bio-agentic-access
  summary_line: 98 operations · 53 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: The Tamarind Bio API host, with routes and no /api prefix (GET /tools, POST /jobs, POST /jobs/validate, GET /jobs/{jobId}, POST /jobs/{jobId}/results, pipelines runs), documented in the LLM guide. Err
  name: Tamarind Bio API (api.tamarind.bio)
  slug: tamarind-bio-api-host
- description: Hosted remote Model Context Protocol server exposing Tamarind tool discovery, job validation, submission, monitoring, file management, pipelines and result download to MCP clients such as Claude, Chat
  name: Tamarind Bio MCP Server
  slug: tamarind-bio-mcp-server
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: The Agent API from Tamarind Bio, for agent.
  name: Tamarind Bio Agent API
  slug: tamarind-bio-agent-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: Assay Portal orders (Adaptyv, Ginkgo, A-Alpha Bio, GenScript)
  name: Tamarind Bio Assays API
  slug: tamarind-bio-assays-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: The custom-tools API from Tamarind Bio, for custom-tools.
  name: Tamarind Bio Custom Tools API
  slug: tamarind-bio-custom-tools-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: File upload and management
  name: Tamarind Bio Files API
  slug: tamarind-bio-files-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: Job submission and management
  name: Tamarind Bio Jobs API
  slug: tamarind-bio-jobs-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: The jobs-public API from Tamarind Bio, for jobs-public.
  name: Tamarind Bio Jobs Public API
  slug: tamarind-bio-jobs-public-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: 'Finetuning: the tools you can finetune (`/models`) and the models you have trained (`/finetuned-models`)'
  name: Tamarind Bio Models API
  slug: tamarind-bio-models-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: The molecules-public API from Tamarind Bio, for molecules-public.
  name: Tamarind Bio Molecules Public API
  slug: tamarind-bio-molecules-public-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: Legacy saved pipelines
  name: Tamarind Bio Pipelines API
  slug: tamarind-bio-pipelines-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: The pipelines-public API from Tamarind Bio, for pipelines-public.
  name: Tamarind Bio Pipelines Public API
  slug: tamarind-bio-pipelines-public-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: The Projects API from Tamarind Bio, for projects.
  name: Tamarind Bio Projects API
  slug: tamarind-bio-projects-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: Job results retrieval
  name: Tamarind Bio Results API
  slug: tamarind-bio-results-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: Org-admin management of your organization's service accounts
  name: Tamarind Bio Service accounts API
  slug: tamarind-bio-service-accounts-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: The tool catalogue
  name: Tamarind Bio Tools API
  slug: tamarind-bio-tools-api
- baseURL: https://app.tamarind.bio
  baseurl_source: declared
  description: Usage statistics
  name: Tamarind Bio Usage API
  slug: tamarind-bio-usage-api
artifact_total: 38
common:
- group: agent
  href: https://artifacts.apis.io/tamarind-bio/agentic-access/tamarind-bio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tamarind-bio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tamarind-bio/rate-limits/tamarind-bio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tamarind-bio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tamarind-bio/plans/tamarind-bio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tamarind-bio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tamarind-bio/rules/tamarind-bio-rules.yml
  title: ''
  type: Spectral
  url: rules/tamarind-bio-rules.yml
- group: design
  href: https://artifacts.apis.io/tamarind-bio/json-ld/tamarind-bio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tamarind-bio-context.jsonld
- group: design
  href: https://artifacts.apis.io/tamarind-bio/vocabulary/tamarind-bio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tamarind-bio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tamarind-bio/data-model/tamarind-bio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tamarind-bio-data-model.yml
- group: build
  href: https://artifacts.apis.io/tamarind-bio/cli/tamarind-bio-cli.yml
  title: ''
  type: CLI
  url: cli/tamarind-bio-cli.yml
- group: design
  href: https://artifacts.apis.io/tamarind-bio/conventions/tamarind-bio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tamarind-bio-conventions.yml
- group: design
  href: https://artifacts.apis.io/tamarind-bio/conventions/tamarind-bio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tamarind-bio-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tamarind.bio
- group: auth
  href: https://artifacts.apis.io/tamarind-bio/security/tamarind-bio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tamarind-bio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tamarind-bio/scopes/tamarind-bio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tamarind-bio-scopes.yml
- group: design
  href: https://artifacts.apis.io/tamarind-bio/errors/tamarind-bio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tamarind-bio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tamarind-bio/conformance/tamarind-bio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tamarind-bio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tamarind-bio/llms/tamarind-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tamarind-bio-llms.txt
- group: agent
  href: https://artifacts.apis.io/tamarind-bio/llms/tamarind-bio-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tamarind-bio-app-llms.txt
- group: other
  href: https://artifacts.apis.io/tamarind-bio/a2a/tamarind-bio-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tamarind-bio-a2a.yml
- group: build
  href: https://artifacts.apis.io/tamarind-bio/mcp/tamarind-bio-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tamarind-bio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tamarind-bio/mcp/tamarind-bio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tamarind-bio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tamarind-bio/well-known/tamarind-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tamarind-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/tamarind-bio/hosts/tamarind-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tamarind-bio-hosts.yml
- group: build
  href: https://artifacts.apis.io/tamarind-bio/integrations/tamarind-bio-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tamarind-bio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tamarind-bio/vendors/tamarind-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tamarind-bio-vendors.yml
- group: build
  href: https://artifacts.apis.io/tamarind-bio/packages/tamarind-bio-packages.yml
  title: ''
  type: SDKs
  url: packages/tamarind-bio-packages.yml
- group: build
  href: https://artifacts.apis.io/tamarind-bio/packages/tamarind-bio-packages.yml
  title: ''
  type: Packages
  url: packages/tamarind-bio-packages.yml
- group: auth
  href: https://artifacts.apis.io/tamarind-bio/authentication/tamarind-bio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tamarind-bio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tamarind-bio/security/tamarind-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tamarind-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tamarind.bio
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tamarind.bio
- group: docs
  title: ''
  type: APIReference
  url: https://app.tamarind.bio/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.tamarind.bio/app
- group: company
  title: ''
  type: Blog
  url: https://www.tamarind.bio/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.tamarind.bio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tamarind.bio/pricing
- group: start
  title: ''
  type: Login
  url: https://app.tamarind.bio/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.tamarind.bio/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.tamarind.bio/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.tamarind.bio/en/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tamarind-Bio
- group: operate
  title: ''
  type: Contact
  url: https://www.tamarind.bio/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tamarind-bio/
- group: other
  title: ''
  type: X
  url: https://x.com/tamarindbio
- group: other
  title: ''
  type: APICatalog
  url: https://app.tamarind.bio/.well-known/api-catalog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.tamarind.bio/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://app.tamarind.bio/privacy-policy
created: '2026-12-23'
description: Tamarind Bio runs hundreds of computational-biology tools - protein structure prediction (AlphaFold, Boltz-2, ESMFold), protein, antibody, peptide and binder design (RFdiffusion, BindCraft, BoltzGen), docking, binding affinity, MSA generation, molecular dynamics, finetuning and pipelines - on managed GPUs behind one uniform job API. Developers and agents reach it through a REST API with an OpenAPI 3.1 contract, a hosted remote MCP server, a Python CLI/SDK (tamarind-cli) and published agent skills.
image: https://framerusercontent.com/assets/AIxJnOsXKc8pPJ6gQsR4j04vV8.png
json_schemas:
- name: PublicCustomToolDetail
  property_count: 31
  slug: tamarind-bio-public-custom-tool-detail
- name: PublicCustomTool
  property_count: 30
  slug: tamarind-bio-public-custom-tool
- name: PublicMolecule
  property_count: 20
  slug: tamarind-bio-public-molecule
- name: PublicToolInfo
  property_count: 7
  slug: tamarind-bio-public-tool-info
- name: ToolInfo
  property_count: 12
  slug: tamarind-bio-tool-info
- name: ValidationResult
  property_count: 15
  slug: tamarind-bio-validation-result
jsonld:
- class_count: 120
  name: Tamarind Bio Context
  property_count: 302
  slug: tamarind-bio-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tamarind.bio requiring OAuth; 66 tools listed.
  name: Tamarind Bio MCP Server
  slug: tamarind-bio-mcp-server
modified: '2026-12-24'
name: Tamarind Bio
nav: Providers
network: true
overview: 'Tamarind Bio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Agent API, Assays API, Custom Tools API, and 14 more. Tagged areas include Company, Computational Biology, Protein Design, Structure Prediction, and Drug Discovery.


  The Tamarind Bio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tamarind Bio''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, changelog, and 39 more developer resources.'
plans:
- name: Tamarind Bio Plans Pricing
  plan_count: 4
  slug: tamarind-bio-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Tamarind Bio Rate Limits
  slug: tamarind-bio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Tamarind Bio API Rules
  rule_count: 63
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 15
  slug: tamarind-bio-rules
scopes:
- name: Tamarind Bio Scopes
  scope_count: 4
  slug: tamarind-bio-scopes
  summary_line: 4 scopes
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.15
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 82.8
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tamarind Bio Authentication
  slug: tamarind-bio-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Tamarind Bio Domain Security
  slug: tamarind-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tamarind Bio Trust Center
  slug: tamarind-bio-trust-center
  summary_line: SOC 2 Type 2
skill_count: 5
skills:
- name: tamarind-bio-create-and-publish-custom-tool
  slug: tamarind-bio-create-and-publish-custom-tool
  url: https://artifacts.apis.io/tamarind-bio/skills/tamarind-bio-create-and-publish-custom-tool.md
- name: tamarind-bio-import-molecules
  slug: tamarind-bio-import-molecules
  url: https://artifacts.apis.io/tamarind-bio/skills/tamarind-bio-import-molecules.md
- name: tamarind-bio-manage-projects
  slug: tamarind-bio-manage-projects
  url: https://artifacts.apis.io/tamarind-bio/skills/tamarind-bio-manage-projects.md
- name: tamarind-bio-run-pipeline-from-template
  slug: tamarind-bio-run-pipeline-from-template
  url: https://artifacts.apis.io/tamarind-bio/skills/tamarind-bio-run-pipeline-from-template.md
- name: tamarind-bio-submit-job
  slug: tamarind-bio-submit-job
  url: https://artifacts.apis.io/tamarind-bio/skills/tamarind-bio-submit-job.md
slug: tamarind-bio
tags:
- Company
- Computational Biology
- Protein Design
- Structure Prediction
- Drug Discovery
- Bioinformatics
- Machine Learning
- MCP
website: https://www.tamarind.bio
---
