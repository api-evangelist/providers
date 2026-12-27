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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Token-authenticated REST API for the Finite State platform, served under /api/public/v0 on the platform host. Interactive Swagger documentation is published per organization at https://[org].finitesta
  name: Finite State Platform API
  slug: platform-api
- description: 'Public, anonymous, read-only JSON-RPC 2.0 API exposing Finite State''s published content: blog posts, resources, videos, events, podcasts and press articles. Four allowlisted methods (content.list, con'
  name: Finite State A2A Content API
  slug: a2a-content-api
- description: 'GraphQL API historically documented at https://platform.finitestate.io/api/v1/graphql and still the transport used by the official Python SDK, which authenticates via a client-credentials exchange at '
  name: Finite State GraphQL API
  slug: graphql-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://finitestate.io/feed
- group: agent
  href: https://artifacts.apis.io/finite-state/mcp/finite-state-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/finite-state-mcp.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/FiniteStateInc/finite-state-sdk-python/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/FiniteStateInc/finite-state-sdk-python/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/FiniteStateInc/finite-state-sdk-python/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/FiniteStateInc/finite-state-sdk-python/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://finitestate.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.finitestate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finitestate.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.finitestate.io/docs/dev-tools/finite-state-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.finitestate.io/docs/get-started
- group: operate
  title: ''
  type: Support
  url: https://finitestate.io/support
- group: company
  title: ''
  type: Blog
  url: https://finitestate.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://finitestate.io/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FiniteStateInc
- group: commercial
  title: ''
  type: Pricing
  url: https://finitestate.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://finitestate.io/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finitestate.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finitestate.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.finitestate.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.finitestate.io/changelog
- group: other
  href: https://artifacts.apis.io/finite-state/a2a/finite-state-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/finite-state-a2a.yml
- group: agent
  href: https://artifacts.apis.io/finite-state/llms/finite-state-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finite-state-llms.txt
- group: agent
  href: https://artifacts.apis.io/finite-state/well-known/finite-state-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finite-state-well-known.yml
- group: build
  href: https://artifacts.apis.io/finite-state/packages/finite-state-packages.yml
  title: ''
  type: Packages
  url: packages/finite-state-packages.yml
- group: build
  href: https://artifacts.apis.io/finite-state/packages/finite-state-packages.yml
  title: ''
  type: SDKs
  url: packages/finite-state-packages.yml
- group: build
  href: https://artifacts.apis.io/finite-state/cli/finite-state-cli.yml
  title: ''
  type: CLI
  url: cli/finite-state-cli.yml
- group: auth
  href: https://artifacts.apis.io/finite-state/authentication/finite-state-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finite-state-authentication.yml
- group: design
  href: https://artifacts.apis.io/finite-state/conventions/finite-state-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finite-state-conventions.yml
- group: design
  href: https://artifacts.apis.io/finite-state/errors/finite-state-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finite-state-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finite-state/conformance/finite-state-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finite-state-conformance.yml
- group: design
  href: https://artifacts.apis.io/finite-state/lifecycle/finite-state-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finite-state-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/finite-state/lifecycle/finite-state-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/finite-state-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/finite-state/security/finite-state-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finite-state-domain-security.yml
- group: design
  href: https://artifacts.apis.io/finite-state/data-model/finite-state-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finite-state-data-model.yml
- group: agent
  href: https://artifacts.apis.io/finite-state/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/finite-state/terms/finite-state-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finite-state-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finite-state/privacy/finite-state-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finite-state-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/finite-state/data-license/finite-state-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finite-state-data-license.yml
created: '2026-08-04'
description: Finite State is a product security platform for connected-device and embedded software manufacturers. It performs binary and firmware composition analysis, source-code scanning and third-party scan ingestion, SBOM generation and lifecycle management (CycloneDX and SPDX), VEX, EPSS- and reachability-based vulnerability prioritization, license-policy enforcement, and evidence-backed compliance reporting for regimes such as the EU Cyber Resilience Act, FDA 524B, ISO 21434 and IEC 62443. Programmatic access is offered through a token-authenticated REST API on the platform host, a legacy GraphQL API with an official Python SDK, the fs-cli command-line tool, and CI/CD integrations for GitHub Actions, Jenkins and Azure DevOps. Finite State also publishes an anonymous, read-only A2A JSON-RPC content API described by an agent card at its canonical well-known path.
image: https://finitestate.io/images/backgrounds/hero-space.jpg
layout: provider
modified: '2026-10-06'
name: Finite State
nav: Providers
network: true
overview: 'Finite State is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Product Security, Software Supply Chain Security, SBOM, Firmware Analysis, and Vulnerability Management.


  Finite State''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 32 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: base
      contribution: 1.45
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 35.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.8
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 58.7
    discoverability: 78.6
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 50.0
  previous_composite: 37.8
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finite-state/finite-state-2026-08-07T165305.png
security:
- kind: authentication
  name: Finite State Authentication
  slug: finite-state-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Finite State Domain Security
  slug: finite-state-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Browse and retrieve Finite State content
  slug: finite-state-browse-content
  url: https://artifacts.apis.io/finite-state/skills/finite-state-browse-content.md
- name: Discover the Finite State agent surface
  slug: finite-state-discover-surface
  url: https://artifacts.apis.io/finite-state/skills/finite-state-discover-surface.md
- name: Search Finite State content
  slug: finite-state-search-content
  url: https://artifacts.apis.io/finite-state/skills/finite-state-search-content.md
slug: finite-state
tags:
- Product Security
- Software Supply Chain Security
- SBOM
- Firmware Analysis
- Vulnerability Management
- Binary Analysis
- Connected Devices
- Compliance
- Cybersecurity
- IoT
- A2A
website: https://finitestate.io
---
