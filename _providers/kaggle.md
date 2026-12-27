---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kaggle public API used by the official kaggle CLI and Python SDK to search, download and publish datasets, models, notebooks (kernels) and competition submissions.
  name: Kaggle
  slug: kaggle
- description: Remote Model Context Protocol server exposing 76 Kaggle tools (competitions, datasets, models, notebooks, benchmarks, forums, hackathons); tools/list is public, tool use requires OAuth (scope resource
  name: Kaggle MCP Server
  slug: kaggle-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/kaggle/cli/kaggle-cli.yml
  title: ''
  type: CLI
  url: cli/kaggle-cli.yml
- group: auth
  href: https://artifacts.apis.io/kaggle/authentication/kaggle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaggle-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kaggle/scopes/kaggle-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kaggle-scopes.yml
- group: agent
  href: https://artifacts.apis.io/kaggle/mcp/kaggle-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kaggle-mcp.yml
- group: other
  href: https://artifacts.apis.io/kaggle/hosts/kaggle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaggle-hosts.yml
- group: build
  href: https://artifacts.apis.io/kaggle/packages/kaggle-packages.yml
  title: ''
  type: SDKs
  url: packages/kaggle-packages.yml
- group: build
  href: https://artifacts.apis.io/kaggle/packages/kaggle-packages.yml
  title: ''
  type: Packages
  url: packages/kaggle-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kaggle.com/blog/
- group: auth
  href: https://artifacts.apis.io/kaggle/security/kaggle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaggle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kaggle.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: docs
  title: ''
  type: Documentation
  url: https://www.kaggle.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaggle.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaggle.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.kaggle.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kaggle
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Kaggle/kaggle-cli
- group: start
  title: ''
  type: SignUp
  url: https://www.kaggle.com/account/login
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kaggle/kaggle-skills
created: '2026-05-28'
description: 'Kaggle (a Google company) is an online community and platform for data scientists and machine learning practitioners: it hosts competitions, public datasets, cloud Notebooks, Models, Benchmarks and Learn courses. Developers reach it programmatically through the official kaggle CLI / Python client (kagglesdk, kagglehub) and a remote MCP server at https://www.kaggle.com/mcp exposing 76 tools, secured with OAuth 2.0 or Kaggle API tokens.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kaggle.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.kaggle.com requiring OAuth; 76 tools listed.
  name: Kaggle MCP Server
  slug: kaggle-mcp-server
modified: '2026-11-11'
name: Kaggle
nav: Providers
network: true
overview: 'Kaggle is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CLI, Competitions, Data Science, Datasets, and MCP.


  Kaggle''s developer surface includes CLI, authentication, engineering blog, documentation, support, signup flow, and 13 more developer resources.'
random_paper: 19
scopes:
- name: Kaggle Scopes
  scope_count: 1
  slug: kaggle-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 13.3
      score: 22.8
      weight: 0.15
    base: 23.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.19
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 25.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaggle/kaggle-2026-06-20T183852.png
security:
- kind: authentication
  name: Kaggle Authentication
  slug: kaggle-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Kaggle Domain Security
  slug: kaggle-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kaggle
tags:
- CLI
- Competitions
- Data Science
- Datasets
- MCP
- Machine Learning
- Open Data
- Public APIs
website: https://www.kaggle.com/
---
