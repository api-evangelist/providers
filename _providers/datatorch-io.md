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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API behind the DataTorch platform for projects, datasets, files, labels and annotations; wrapped by the datatorch Python SDK and CLI. Authenticated with an API key in the datatorch-api-key hea
  name: DataTorch GraphQL API
  slug: datatorch-graphql-api
- description: 'Remote MCP server (Streamable HTTP) scoped to one DataTorch project per key: write, validate, save and run pipelines, create and rename datasets, upload files, read files and open pictures, and tag fi'
  name: DataTorch MCP Server
  slug: datatorch-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/datatorch-io/rate-limits/datatorch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datatorch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datatorch-io/plans/datatorch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datatorch-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/datatorch-io/cli/datatorch-io-cli.yml
  title: ''
  type: CLI
  url: cli/datatorch-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/datatorch-io/changelog/datatorch-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datatorch-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/datatorch-io/conventions/datatorch-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datatorch-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/datatorch-io/authentication/datatorch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datatorch-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datatorch-io/scopes/datatorch-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/datatorch-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/datatorch-io/lifecycle/datatorch-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/datatorch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datatorch-io/lifecycle/datatorch-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datatorch-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datatorch-io/conformance/datatorch-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datatorch-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datatorch-io/llms/datatorch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datatorch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/datatorch-io/mcp/datatorch-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datatorch-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datatorch-io/well-known/datatorch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datatorch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/datatorch-io/hosts/datatorch-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/datatorch-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/datatorch-io/integrations/datatorch-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/datatorch-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/datatorch-io/vendors/datatorch-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/datatorch-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/datatorch-io/packages/datatorch-io-packages.yml
  title: ''
  type: SDKs
  url: packages/datatorch-io-packages.yml
- group: build
  href: https://artifacts.apis.io/datatorch-io/packages/datatorch-io-packages.yml
  title: ''
  type: Packages
  url: packages/datatorch-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/datatorch-io/security/datatorch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datatorch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datatorch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datatorch.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datatorch.io/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.datatorch.io/tutorial-graphql-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datatorch
- group: company
  title: ''
  type: Blog
  url: https://datatorch.io/resources
- group: operate
  title: ''
  type: Support
  url: https://datatorch.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://datatorch.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://datatorch.io/register
- group: start
  title: ''
  type: Login
  url: https://datatorch.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datatorch.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datatorch.io/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/datatorch/python
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://datatorch.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://datatorch.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://datatorch.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://datatorch.io/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://datatorch.io/api/mcp
  - status: 200
    url: https://datatorch.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: DataTorch (DataTorch, Inc., a Delaware corporation) is a collaborative image annotation platform for teams that build their own imaging models, with pipelines and self-hosted runners, multi-channel microscopy review and openly licensed public datasets. Developers integrate through a GraphQL API, the datatorch Python SDK and CLI, and a remote MCP server that lets Claude Code, Codex or Cursor write and run pipelines, build datasets, upload and tag files in a project.
image: https://datatorch.io/next/social-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at datatorch.io over streamable HTTP requiring an API key; 5 tools listed.
  name: DataTorch MCP server
  slug: datatorch-mcp-server
modified: '2026-12-24'
name: DataTorch
nav: Providers
network: true
overview: 'DataTorch is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image Annotation, Computer Vision, Machine Learning, and Datasets.


  DataTorch''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 29 more developer resources.'
plans:
- name: DataTorch Plans Pricing
  plan_count: 4
  slug: datatorch-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 8
  name: DataTorch Rate Limits
  slug: datatorch-io-rate-limits
scopes:
- name: DataTorch Scopes
  scope_count: 3
  slug: datatorch-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.87
      facet: regulatory
      mean: 15.1
      score: 40.9
      weight: 0.15
    base: 43.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DataTorch Authentication
  slug: datatorch-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: DataTorch Domain Security
  slug: datatorch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datatorch-io
tags:
- Company
- Image Annotation
- Computer Vision
- Machine Learning
- Datasets
- Microscopy
- GraphQL
- MCP
- Pipelines
website: https://datatorch.io/
---
