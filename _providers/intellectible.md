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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API for programmatic access to Intellectible projects - list and run workflows synchronously, and manage Library files (create signed upload URLs, upload bytes, finalize, retrieve, list, and d
  name: Intellectible Public API
  slug: intellectible-public-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://intellectible.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.intellectible.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.intellectible.com/docs/guides/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.intellectible.com/docs/api-reference/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.intellectible.com/docs/editor-tutorials/tutorial-0-get-started
- group: company
  title: ''
  type: Blog
  url: https://intellectible.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.intellectible.com
- group: auth
  href: https://artifacts.apis.io/intellectible/authentication/intellectible-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intellectible-authentication.yml
- group: build
  href: https://artifacts.apis.io/intellectible/packages/intellectible-packages.yml
  title: ''
  type: Packages
  url: packages/intellectible-packages.yml
- group: build
  href: https://artifacts.apis.io/intellectible/packages/intellectible-packages.yml
  title: ''
  type: SDKs
  url: packages/intellectible-packages.yml
- group: design
  href: https://artifacts.apis.io/intellectible/conventions/intellectible-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intellectible-conventions.yml
- group: agent
  href: https://artifacts.apis.io/intellectible/mcp/intellectible-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/intellectible-mcp.yml
- group: auth
  href: https://artifacts.apis.io/intellectible/security/intellectible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellectible-domain-security.yml
created: '2026-07-17'
description: Intellectible is an AI build platform for enterprise service providers - federal and state government contractors (GovCon), professional services firms, and economic development organizations - that turns portals, emails, CRM data, and market signals into structured opportunity, proposal, pricing, and knowledge workflows. Its horizontal build environment (project workspaces, visual workflows, document libraries, PostgreSQL databases, applications, pages, jobs, and queues) is exposed programmatically through the Intellectible Public API and a Code Execution SDK, letting teams run workflows synchronously, manage Library files, and query project databases directly from code.
image: https://intellectible.com/
layout: provider
modified: '2026-07-19'
name: Intellectible
nav: Providers
network: true
overview: 'Intellectible is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Government, GovCon, and Proposals.


  Intellectible''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, and 8 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.92
      facet: regulatory
      mean: 13.3
      score: 7.2
      weight: 0.15
    base: 18.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 17.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intellectible/intellectible-2026-07-25T222643.png
security:
- kind: authentication
  name: Intellectible Authentication
  slug: intellectible-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Intellectible Domain Security
  slug: intellectible-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intellectible
tags:
- Company
- Artificial Intelligence
- Government
- GovCon
- Proposals
- CRM
- Workflow Automation
- Pricing
- Knowledge Management
- Enterprise Software
- Professional Services
website: https://intellectible.com/
---
