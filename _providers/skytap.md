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
  - '{''url'': ''http://www.skytap.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.kyndryl.com/us/en/services/cloud-uplift — a different registrable domain (skytap.com -> kyndryl.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing Skytap environments (configurations), VMs, networks, templates, users, projects, assets and webhooks. v2 adds filtering, sorting and pagination; v1 remains for operations not yet
  name: Skytap Cloud REST API
  slug: skytap-cloud-rest-api
artifact_total: 4
asyncapis:
- description: ''
  name: Skytap Webhooks
  slug: skytap-webhooks
common:
- group: company
  title: ''
  type: Website
  url: http://www.skytap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.skytap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.skytap.com/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://help.skytap.com/API_v2_Documentation.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.skytap.com/api-quick-start.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skytap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skytap.com
- group: company
  title: ''
  type: Blog
  url: https://www.skytap.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.skytap.com/
- group: operate
  title: ''
  type: Support
  url: https://help.skytap.com/
- group: build
  href: https://artifacts.apis.io/skytap/packages/skytap-packages.yml
  title: ''
  type: Packages
  url: packages/skytap-packages.yml
- group: build
  href: https://artifacts.apis.io/skytap/packages/skytap-packages.yml
  title: ''
  type: SDKs
  url: packages/skytap-packages.yml
- group: auth
  href: https://artifacts.apis.io/skytap/authentication/skytap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skytap-authentication.yml
- group: design
  href: https://artifacts.apis.io/skytap/conventions/skytap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skytap-conventions.yml
- group: design
  href: https://artifacts.apis.io/skytap/errors/skytap-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/skytap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/skytap/lifecycle/skytap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skytap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skytap/data-model/skytap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skytap-data-model.yml
- group: design
  href: https://artifacts.apis.io/skytap/conformance/skytap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skytap-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.skytap.com/blog/skytap-offers-pci-and-iso-27001-compliance-for-ibm-power-workloads-in-azure/
- group: auth
  href: https://artifacts.apis.io/skytap/security/skytap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skytap-domain-security.yml
- group: design
  href: https://artifacts.apis.io/skytap/asyncapi/skytap-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/skytap-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/skytap/well-known/skytap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skytap-well-known.yml
- group: agent
  href: https://artifacts.apis.io/skytap/mcp/skytap-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/skytap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skytap/llms/skytap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skytap-llms.txt
created: '2026-07-17'
description: Skytap (now delivered as Kyndryl Cloud Uplift) is a cloud service for running IBM Power (AIX, IBM i) and x86 workloads natively in Microsoft Azure, enabling enterprises to lift-and-shift traditional data-center applications into self-service, on-demand virtual environments without re-architecting them. The Skytap Cloud REST API (v1 and v2, hosted at cloud.skytap.com, HTTP Basic auth with an API token) programmatically manages environments (configurations), virtual machines, networks, templates, users, projects, assets, public IPs, schedules, usage reports and webhooks. It is the engine behind Skytap's official Terraform provider, Go SDK, PowerShell module, and Ansible and Vagrant integrations. Skytap is a portfolio company of Insight Partners.
image: https://www.skytap.com/wp-content/uploads/2021/03/skytap-logo.png
layout: provider
modified: '2026-07-21'
name: Skytap
nav: Providers
network: true
overview: 'Skytap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, IBM Power, Infrastructure-as-a-Service, and Application Modernization.


  The Skytap catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Skytap''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, support, authentication, and 17 more developer resources.'
random_paper: 28
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 13.2
      score: 10.5
      weight: 0.15
    base: 36.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.48
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 36.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skytap/skytap-2026-09-02T155821.png
security:
- kind: authentication
  name: Skytap Authentication
  slug: skytap-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Skytap Domain Security
  slug: skytap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skytap
tags:
- Company
- Cloud
- IBM Power
- Infrastructure-as-a-Service
- Application Modernization
- Microsoft Azure
- Virtual Machines
- DevOps
- REST API
website: http://www.skytap.com/
---
