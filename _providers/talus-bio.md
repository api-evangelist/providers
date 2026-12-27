---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Talus Bio Agentic Access
  operation_count: 17
  slug: talus-bio-agentic-access
  summary_line: 17 operations · 4 acting
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server that lets AI agents such as Claude and ChatGPT find targets and libraries, estimate and run screens, and read results on the user's Ptarmigan-1 account. Clients conne
  name: Ptarmigan-1 MCP Server
  slug: ptarmigan-1-mcp
- baseURL: https://ptarmigan.app
  baseurl_source: declared
  description: The Balance API from Talus Bio, for balance.
  name: Talus Bio Balance API
  slug: talus-bio-balance-api
- baseURL: https://ptarmigan.app
  baseurl_source: declared
  description: The Compound Collections API from Talus Bio, for compound collections.
  name: Talus Bio Compound Collections API
  slug: talus-bio-compound-collections-api
- baseURL: https://ptarmigan.app
  baseurl_source: declared
  description: The Proteins API from Talus Bio, for proteins.
  name: Talus Bio Proteins API
  slug: talus-bio-proteins-api
- baseURL: https://ptarmigan.app
  baseurl_source: declared
  description: The Reference API from Talus Bio, for reference.
  name: Talus Bio Reference API
  slug: talus-bio-reference-api
- baseURL: https://ptarmigan.app
  baseurl_source: declared
  description: The Screens API from Talus Bio, for screens.
  name: Talus Bio Screens API
  slug: talus-bio-screens-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/talus-bio/llms/talus-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talus-bio-llms.txt
- group: agent
  href: https://artifacts.apis.io/talus-bio/agentic-access/talus-bio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/talus-bio-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/talus-bio/rate-limits/talus-bio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/talus-bio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/talus-bio/plans/talus-bio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/talus-bio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/talus-bio/rules/talus-bio-rules.yml
  title: ''
  type: Spectral
  url: rules/talus-bio-rules.yml
- group: design
  href: https://artifacts.apis.io/talus-bio/json-ld/talus-bio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/talus-bio-context.jsonld
- group: design
  href: https://artifacts.apis.io/talus-bio/vocabulary/talus-bio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/talus-bio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/talus-bio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/talus-bio/data-model/talus-bio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/talus-bio-data-model.yml
- group: design
  href: https://artifacts.apis.io/talus-bio/conventions/talus-bio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/talus-bio-conventions.yml
- group: design
  href: https://artifacts.apis.io/talus-bio/conventions/talus-bio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/talus-bio-conventions.yml
- group: design
  href: https://artifacts.apis.io/talus-bio/errors/talus-bio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/talus-bio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/talus-bio/conformance/talus-bio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/talus-bio-conformance.yml
- group: other
  href: https://artifacts.apis.io/talus-bio/overlays/talus-bio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/talus-bio-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/talus-bio/mcp/talus-bio-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/talus-bio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/talus-bio/mcp/talus-bio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/talus-bio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/talus-bio/well-known/talus-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talus-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/talus-bio/hosts/talus-bio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/talus-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/talus-bio/vendors/talus-bio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/talus-bio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/talus-bio/authentication/talus-bio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/talus-bio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/talus-bio/security/talus-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talus-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.talus.bio
- group: company
  title: ''
  type: Blog
  url: https://www.talus.bio/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.talus.bio/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.talus.bio/terms/
- group: company
  title: ''
  type: Newsroom
  url: https://www.talus.bio/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.talus.bio/team/
- group: company
  title: ''
  type: Careers
  url: https://www.talus.bio/careers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ptarmigan.app/
- group: docs
  title: ''
  type: Documentation
  url: https://ptarmigan.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ptarmigan.app/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://ptarmigan.app/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://ptarmigan.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://ptarmigan.app/signup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/talus-bio/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TalusBio
- group: company
  title: ''
  type: BlogRSS
  url: https://www.talus.bio/blog/index.xml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ptarmigan.app/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://ptarmigan.app/privacy
created: '2026-12-23'
description: Talus Bio is a Seattle drug-discovery company that builds structure-free AI models and functional proteomics technology. Its flagship model, Ptarmigan-1, predicts how proteins and small molecules engage from protein sequence alone, without a 3D structure or known pocket, and its MARMOT technology measures compound-protein interactions in living human cells. Ptarmigan-1 is offered at ptarmigan.app as a web app, a REST API with a published OpenAPI contract, and a remote MCP server for AI agents, billed per binding prediction from a prepaid balance.
image: https://www.talus.bio/og/og-default.818683dd4713a5f266c4522f97a2e0e0a8150cbcee2e0ad6a0a05174cea57e83.png
json_schemas:
- name: CancelledScreen
  property_count: 12
  slug: talus-bio-cancelled-screen
- name: CompletedScreen
  property_count: 15
  slug: talus-bio-completed-screen
- name: FailedScreen
  property_count: 14
  slug: talus-bio-failed-screen
- name: QueuedScreen
  property_count: 13
  slug: talus-bio-queued-screen
- name: ReferenceBuildOut
  property_count: 11
  slug: talus-bio-reference-build-out
- name: RunningScreen
  property_count: 14
  slug: talus-bio-running-screen
jsonld:
- class_count: 41
  name: Talus Bio Context
  property_count: 97
  slug: talus-bio-context
layout: provider
mcp_servers:
- description: Remote MCP server at ptarmigan.app requiring OAuth; 12 tools listed.
  name: Ptarmigan-1 MCP Server
  slug: ptarmigan-1-mcp-server
modified: '2026-12-24'
name: Talus Bio
nav: Providers
network: true
overview: 'Talus Bio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Balance API, Compound Collections API, Proteins API, and 3 more. Tagged areas include Company, Drug Discovery, Biotechnology, Artificial Intelligence, and Proteomics.


  The Talus Bio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Talus Bio''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Talus Bio Plans Pricing
  plan_count: 1
  slug: talus-bio-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Talus Bio Rate Limits
  slug: talus-bio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Talus Bio API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 5
  slug: talus-bio-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 12.1
      score: 19.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.16
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 52.9
    discoverability: 78.3
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Talus Bio Authentication
  slug: talus-bio-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Talus Bio Domain Security
  slug: talus-bio-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: talus-bio-create-screen-and-retrieve-results
  slug: talus-bio-create-screen-and-retrieve-results
  url: https://artifacts.apis.io/talus-bio/skills/talus-bio-create-screen-and-retrieve-results.md
- name: talus-bio-upload-compound-library
  slug: talus-bio-upload-compound-library
  url: https://artifacts.apis.io/talus-bio/skills/talus-bio-upload-compound-library.md
slug: talus-bio
tags:
- Company
- Drug Discovery
- Biotechnology
- Artificial Intelligence
- Proteomics
- Machine Learning
- MCP
- Life Sciences
website: https://www.talus.bio
---
