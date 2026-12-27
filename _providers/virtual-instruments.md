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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Global View APIs for alerts, external alert ingestion, and on-prem storage dashboards. Function-based JSON POST bodies over a Solr-style query engine, served from the Virtana cloud platform.
  name: Virtana Global View API
  slug: virtana-global-view-api
- description: Versioned REST API (/api/sdk/p/2/...) with ~11 top-level endpoints (inventory, schema, and more). OpenAPI/Swagger is downloadable from the IO appliance (releases 7.1.0+). Per-endpoint rate limiting ap
  name: Virtana Infrastructure Observability Public API
  slug: virtana-infrastructure-observability-public-api
- description: Cloud Cost Management (CCM) APIs exposing the cost/usage slicing available in the Virtana Platform UI for integration into user dashboards, including filter-by options on API calls to retrieve alert a
  name: Virtana Cloud Cost Management API
  slug: virtana-cloud-cost-management-api
artifact_total: 8
asyncapis:
- description: ''
  name: Virtual Instruments Webhooks
  slug: virtual-instruments-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/virtual-instruments/security/virtual-instruments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtual-instruments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.virtana.com/
- group: start
  title: ''
  type: Portal
  url: https://docs.virtana.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.virtana.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.virtana.com/en/global-view/using-global-view-apis.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.virtana.com/en/infrastructure-observability/io-user-guide/public-api/getting-started-with-the-public-api.html
- group: operate
  title: ''
  type: Support
  url: https://www.virtana.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.virtana.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.cloud.virtana.com/ui/new-signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtana.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtana.com/legal-notices/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.virtana.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.virtana.com/en/what-s-new-in-virtana-.html
- group: operate
  href: https://artifacts.apis.io/virtual-instruments/changelog/virtual-instruments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/virtual-instruments-changelog.yml
- group: learn
  title: ''
  type: Training
  url: https://training.virtana.com
- group: auth
  href: https://artifacts.apis.io/virtual-instruments/authentication/virtual-instruments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virtual-instruments-authentication.yml
- group: design
  href: https://artifacts.apis.io/virtual-instruments/conventions/virtual-instruments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/virtual-instruments-conventions.yml
- group: design
  href: https://artifacts.apis.io/virtual-instruments/errors/virtual-instruments-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/virtual-instruments-problem-types.yml
- group: design
  href: https://artifacts.apis.io/virtual-instruments/lifecycle/virtual-instruments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virtual-instruments-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/virtual-instruments/mcp/virtual-instruments-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/virtual-instruments-mcp.yml
- group: design
  href: https://artifacts.apis.io/virtual-instruments/conformance/virtual-instruments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virtual-instruments-conformance.yml
- group: agent
  href: https://artifacts.apis.io/virtual-instruments/llms/virtual-instruments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virtual-instruments-llms.txt
- group: build
  href: https://artifacts.apis.io/virtual-instruments/packages/virtual-instruments-packages.yml
  title: ''
  type: Packages
  url: packages/virtual-instruments-packages.yml
- group: auth
  href: https://artifacts.apis.io/virtual-instruments/security/virtual-instruments-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/virtual-instruments-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.virtana.com/trust/
- group: design
  href: https://artifacts.apis.io/virtual-instruments/asyncapi/virtual-instruments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/virtual-instruments-webhooks.yml
- group: start
  href: https://artifacts.apis.io/virtual-instruments/sandbox/virtual-instruments-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/virtual-instruments-sandbox.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/virtual-instruments
- group: other
  href: https://artifacts.apis.io/virtual-instruments/privacy/virtual-instruments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virtual-instruments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/virtual-instruments/compliance/virtual-instruments-compliance.yml
  title: ''
  type: Attestations
  url: compliance/virtual-instruments-compliance.yml
created: '2026-07-17'
description: Virtana (formerly Virtual Instruments) is an AI-powered hybrid infrastructure observability company whose platform monitors and optimizes performance, cost, and risk across on-premises, colocation, and cloud environments. The platform spans Infrastructure Observability, Container Observability, Application and Service Observability, AI Factory (GPU/AI workload) Observability, Storage Load Testing, and Cloud Cost Management. Virtana exposes public developer surfaces — the Global View APIs (alerts, external alert ingestion, on-prem storage dashboards), the Infrastructure Observability Public REST API (/api/sdk/p/2), and a Cloud Cost Management API — all secured with OAuth2 client-credentials bearer tokens, plus an official Model Context Protocol (MCP) server that gives AI agents live access to metric, alert, inventory, relationship, and schema data over streaming HTTP.
image: https://www.virtana.com/wp-content/uploads/2023/09/virtana-logo.svg
layout: provider
mcp_servers:
- description: Virtana publishes an official Model Context Protocol (MCP) server surface for its observability platform. Two product endpoints are offered — Global View (GV) and Infrastructure Observability (IO) — e
  name: Virtana (Virtual Instruments) MCP Server
  slug: virtual-instruments-mcp-yml
modified: '2026-07-21'
name: Virtana (Virtual Instruments)
nav: Providers
network: true
overview: 'Virtana (Virtual Instruments) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Observability, Monitoring, and Storage.


  The Virtana (Virtual Instruments) catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Virtana (Virtual Instruments)''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 23 more developer resources.'
random_paper: 8
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 45.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.61
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 80.0
    operational_transparency: 40.5
  previous_composite: 46.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virtual-instruments/virtual-instruments-2026-08-17T082756.png
security:
- kind: authentication
  name: Virtana (Virtual Instruments) Authentication
  slug: virtual-instruments-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Virtana (Virtual Instruments) Domain Security
  slug: virtual-instruments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Virtana (Virtual Instruments) Trust Center
  slug: virtual-instruments-trust-center
  summary_line: SOC 2 Type II, TX-RAMP Level 2, CSA STAR Registry
slug: virtual-instruments
tags:
- Company
- Infrastructure
- Observability
- Monitoring
- Storage
- Cloud Cost Management
- AIOps
- Performance
- Alerts
- MCP
website: https://www.virtana.com/
---
