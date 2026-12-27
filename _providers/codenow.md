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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned REST API for the CodeNOW platform covering applications, components, containers, libraries, builds, releases, triggers, deployments, environments, clusters, managed services, labels, teams a
  name: CodeNOW API
  slug: codenow-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.codenow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.codenow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codenow.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.codenow.com/category/application/vnd.codenow.v1+json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codenow.com/manuals
- group: auth
  href: https://artifacts.apis.io/codenow/authentication/codenow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codenow-authentication.yml
- group: agent
  href: https://artifacts.apis.io/codenow/mcp/codenow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codenow-mcp.yml
- group: operate
  href: https://artifacts.apis.io/codenow/rate-limits/codenow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codenow-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/codenow/lifecycle/codenow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codenow-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codenow.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.codenow.com/en/product/roadmap
- group: operate
  href: https://artifacts.apis.io/codenow/changelog/codenow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codenow-changelog.yml
- group: design
  href: https://artifacts.apis.io/codenow/conventions/codenow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codenow-conventions.yml
- group: design
  href: https://artifacts.apis.io/codenow/conformance/codenow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codenow-conformance.yml
- group: design
  href: https://artifacts.apis.io/codenow/data-model/codenow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codenow-data-model.yml
- group: auth
  href: https://artifacts.apis.io/codenow/security/codenow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codenow-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/codenow/llms/codenow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codenow-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.codenow.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://support.codenow.com/
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/mjtQeHYFvJ
- group: start
  title: ''
  type: SignUp
  url: https://cloud.codenow.com
- group: start
  title: ''
  type: Login
  url: https://cloud.codenow.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codenow.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codenow.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/codenow/terms/codenow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codenow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codenow/privacy/codenow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codenow-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/codenow/data-license/codenow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codenow-data-license.yml
created: '2026-07-17'
description: CodeNOW is a Prague-based governance and execution platform for AI-scale software delivery — a control plane that determines how software moves through the SDLC regardless of whether a human or an AI agent wrote it. Founded by an ex-IBM team, CodeNOW provides a governed execution layer that enforces organizational policies and standards across human and non-human actors, making every action auditable, stoppable, and structurally controlled. The platform manages applications, components, containers, libraries, builds, releases, deployments, environments and Kubernetes clusters, and is available in cloud, on-premises, and air-gapped deployments. It exposes a versioned REST API (media-type versioning) authenticated with an API key, plus an official Model Context Protocol (MCP) server that wraps the API so AI assistants and agents can operate the platform directly.
image: https://www.codenow.com/img/CN-icon-40x42px-dark-forwhite-bg.png
layout: provider
mcp_servers:
- description: 'Official Model Context Protocol server that wraps the CodeNOW REST API, exposing CodeNOW platform operations as typed tools for AI assistants and agents (including Claude). Provides full API coverage '
  name: CodeNOW MCP Server
  slug: codenow
modified: '2026-07-18'
name: CodeNOW
nav: Providers
network: true
overview: 'CodeNOW is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, Software Delivery, Platform Engineering, and Governance.


  CodeNOW''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 20 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 1
  name: CodeNOW Rate Limits
  slug: codenow-rate-limits
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 29.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 29.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codenow/codenow-2026-07-25T205923.png
security:
- kind: authentication
  name: CodeNOW Authentication
  slug: codenow-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: CodeNOW Domain Security
  slug: codenow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codenow
tags:
- Company
- DevOps
- Software Delivery
- Platform Engineering
- Governance
- AI Agents
- CI/CD
- Deployment
- Kubernetes
- MCP
website: https://www.codenow.com/
---
