---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://platform.aignostics.com/api/v1
  baseurl_source: declared
  description: The Public API from Aignostics — 21 operation(s) for public.
  name: Aignostics Public API
  phrasing_intents:
  - id: list_applications_v1_applications_get
    intent: List the applications available to my organization
    question: Which computational pathology applications can my organization use?
  - id: read_application_by_id_v1_applications__application_id__get
    intent: Get details of one application
    question: What does a specific application do and how is it described?
  - id: application_version_details_v1_applications__application_id__versions__version__get
    intent: Get details of an application version
    question: What version of an application is available to my organization?
  - id: get_me_v1_me_get
    intent: Get my user identity
    question: How do I check which user profile and organization my requests are running under?
  - id: list_runs_v1_runs_get
    intent: List my processing runs
    question: What runs have I submitted?
  - id: create_run_v1_runs_post
    intent: Start a processing run
    question: How do I submit slides for processing with a computational pathology application?
  - id: get_run_v1_runs__run_id__get
    intent: Get a run's status
    question: Has my run finished processing yet?
  - id: delete_run_items_v1_runs__run_id__artifacts_delete
    intent: Delete a run's artifacts
    question: Can I delete the output artifacts of a finished run?
  phrasing_ops: 14
  slug: aignostics-public-api
artifact_total: 14
asyncapis:
- description: ''
  name: Aignostics Event Surface
  slug: aignostics-event-surface
common:
- group: other
  href: https://artifacts.apis.io/aignostics/capabilities/aignostics-capability-edges.yml
  title: Aignostics Business Capability Map
  type: CapabilityMap
  url: capabilities/aignostics-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.aignostics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aignostics.readthedocs.io/en/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://aignostics.readthedocs.io/en/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://aignostics.readthedocs.io/en/latest/api_explorer_v1.html
- group: start
  title: ''
  type: GettingStarted
  url: https://aignostics.readthedocs.io/en/latest/get_started_api.html
- group: start
  title: ''
  type: SignUp
  url: https://platform.aignostics.com/
- group: operate
  title: ''
  type: Support
  url: https://www.aignostics.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.aignostics.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aignostics
- group: start
  title: ''
  type: Console
  url: https://platform.aignostics.com/api/v1/docs
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/aignostics/python-sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aignostics.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aignostics.com/
- group: design
  href: https://artifacts.apis.io/aignostics/lifecycle/aignostics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aignostics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aignostics/changelog/aignostics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aignostics-changelog.yml
- group: build
  href: https://artifacts.apis.io/aignostics/packages/aignostics-packages.yml
  title: ''
  type: Packages
  url: packages/aignostics-packages.yml
- group: build
  href: https://artifacts.apis.io/aignostics/packages/aignostics-packages.yml
  title: ''
  type: SDKs
  url: packages/aignostics-packages.yml
- group: build
  href: https://artifacts.apis.io/aignostics/cli/aignostics-cli.yml
  title: ''
  type: CLI
  url: cli/aignostics-cli.yml
- group: auth
  href: https://artifacts.apis.io/aignostics/authentication/aignostics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aignostics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aignostics/scopes/aignostics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aignostics-scopes.yml
- group: design
  href: https://artifacts.apis.io/aignostics/conventions/aignostics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aignostics-conventions.yml
- group: design
  href: https://artifacts.apis.io/aignostics/errors/aignostics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aignostics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aignostics/data-model/aignostics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aignostics-data-model.yml
- group: design
  href: https://artifacts.apis.io/aignostics/conformance/aignostics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aignostics-conformance.yml
- group: operate
  href: https://artifacts.apis.io/aignostics/rate-limits/aignostics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aignostics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aignostics/plans/aignostics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aignostics-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aignostics/security/aignostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aignostics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aignostics/security/aignostics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aignostics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aignostics/security/aignostics-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aignostics-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/aignostics/mcp/aignostics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aignostics-mcp.yml
- group: build
  href: https://artifacts.apis.io/aignostics/mcp/aignostics-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aignostics-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aignostics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aignostics/llms/aignostics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aignostics-llms.txt
- group: other
  href: https://artifacts.apis.io/aignostics/overlays/aignostics-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aignostics-platform-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aignostics/privacy/aignostics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aignostics-privacy-policy.yml
created: '2026-09-14'
description: 'Aignostics GmbH is a Berlin-based computational pathology company, spun out of Charite Universitaetsmedizin Berlin, that builds AI foundation models and analysis applications for whole slide images (WSI). Its commercial surface is the Aignostics Platform, a cloud service that runs computational pathology applications - Atlas H&E-TME tumor-microenvironment profiling is the flagship - on dedicated NVIDIA GPU infrastructure, with a per-organization Google Cloud Storage bucket and Auth0-backed enterprise SSO. The Platform is reachable three ways: a browser Console, an open-source Python SDK (Launchpad desktop app, CLI, client library and an in-development MCP server), and a public REST contract - the Aignostics Platform API, an OpenAPI 3.1.0 document with 26 operations served unauthenticated at https://platform.aignostics.com/api/v1/openapi.json. The API covers application and version discovery, run submission and cancellation, per-item result and artifact retrieval, custom metadata
  with checksum-guarded writes, and an access-grant / share-token sharing model. Access is organization-scoped: there is no anonymous access and no organization-wide API key.'
finops:
- has_sources: true
  method: derived
  name: Aignostics Finops
  primary_unit: ''
  service_category: ''
  slug: aignostics-finops
  template: true
image: https://cdn.prod.website-files.com/67adb01f31489469b513304a/67eec0230902714317f91424_ag-logo.svg
layout: provider
mcp_servers:
- description: Aignostics ships a runnable MCP server inside its Python SDK. `aignostics mcp run` starts a FastMCP server over stdio transport (MCP_TRANSPORT = "stdio" in utils/_mcp.py) named "Central Aignostics MCP
  name: Central Aignostics MCP Server
  slug: central-aignostics-mcp-server
modified: '2026-09-14'
name: Aignostics
nav: Providers
network: true
overview: 'Aignostics publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Health, and Healthcare.


  The Aignostics catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Aignostics'' developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, developer console, and 29 more developer resources.'
plans:
- name: Aignostics Plans Pricing
  plan_count: 0
  slug: aignostics-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Aignostics Rate Limits
  slug: aignostics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Aignostics API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 4
  slug: aignostics-rules
scopes:
- name: Aignostics Scopes
  scope_count: 0
  slug: aignostics-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.25
      facet: regulatory
      mean: 12.1
      score: 33.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 50.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.47
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 18.1
    contract_governance: 18.2
    contract_quality: 65.2
    developer_ergonomics: 80.8
    discoverability: 65.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 33.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/aignostics/aignostics-2026-10-11T093258.png
security:
- kind: authentication
  name: Aignostics Authentication
  slug: aignostics-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Aignostics Domain Security
  slug: aignostics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aignostics Vulnerability Disclosure
  slug: aignostics-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: aignostics-collect-run-results
  slug: aignostics-collect-run-results
  url: https://artifacts.apis.io/aignostics/skills/aignostics-collect-run-results.md
- name: aignostics-share-run-results
  slug: aignostics-share-run-results
  url: https://artifacts.apis.io/aignostics/skills/aignostics-share-run-results.md
- name: aignostics-submit-slide-analysis-run
  slug: aignostics-submit-slide-analysis-run
  url: https://artifacts.apis.io/aignostics/skills/aignostics-submit-slide-analysis-run.md
slug: aignostics
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Health
- Healthcare
- Life Sciences
- Pathology
- Medical Imaging
- Digital Pathology
- Oncology
- Biotechnology
- Research
- Germany
website: https://www.aignostics.com/
---
