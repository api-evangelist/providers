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
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mambu's REST API v2 for core banking — clients, loan accounts, deposit accounts, transactions, and related resources. Tenant-scoped host, HTTPS Basic or apikey auth, Idempotency-Key supported for writ
  name: Mambu API v2
  slug: mambu-api-v2
artifact_total: 5
asyncapis:
- description: ''
  name: Mambu Events
  slug: mambu-events
common:
- group: company
  title: ''
  type: Blog
  url: https://mambu.com/en/insights/articles
- group: company
  title: ''
  type: Website
  url: https://www.mambu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mambu.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mambu.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mambu.com/api/
- group: operate
  title: ''
  type: Support
  url: https://support.mambu.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mambu.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mambu.com/en/legal/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mambu.com/release-notes/
- group: auth
  href: https://artifacts.apis.io/mambu/authentication/mambu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mambu-authentication.yml
- group: design
  href: https://artifacts.apis.io/mambu/conventions/mambu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mambu-conventions.yml
- group: design
  href: https://artifacts.apis.io/mambu/conventions/mambu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mambu-conventions.yml
- group: design
  href: https://artifacts.apis.io/mambu/asyncapi/mambu-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/mambu-events.yml
- group: design
  href: https://artifacts.apis.io/mambu/lifecycle/mambu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mambu-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.mambu.com/api/
- group: design
  href: https://artifacts.apis.io/mambu/conformance/mambu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mambu-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mambu/security/mambu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mambu-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mambu/llms/mambu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mambu-llms.txt
- group: agent
  href: https://artifacts.apis.io/mambu/mcp/mambu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mambu-mcp.yml
- group: build
  href: https://artifacts.apis.io/mambu/packages/mambu-packages.yml
  title: ''
  type: Packages
  url: packages/mambu-packages.yml
- group: build
  href: https://artifacts.apis.io/mambu/packages/mambu-packages.yml
  title: ''
  type: SDKs
  url: packages/mambu-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mambu-gmbh
- group: other
  href: https://artifacts.apis.io/mambu/privacy/mambu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mambu-privacy-policy.yml
created: '2026-07-17'
description: Mambu is a SaaS cloud banking platform — a composable, API-first core banking engine that financial institutions use to build and run lending, deposit, payment, and Islamic banking products. Banks, neobanks, fintechs, lenders, and non-financial brands (telcos, retailers) use Mambu to modernize legacy cores and launch products faster, operating across 65+ countries and serving 230M+ end users. Mambu exposes a REST API v2 (with separate Payments, Streaming, and Audit Trail APIs), customizable webhooks, and a resumable event-streaming surface, secured with HTTPS Basic auth or apikey headers and supporting Idempotency-Key for safe writes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mambu.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 2 tools listed.
  name: Mambu MCP Server
  slug: mmcp
modified: '2026-10-06'
name: Mambu
nav: Providers
network: true
overview: 'Mambu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Core Banking, and Lending.


  The Mambu catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Mambu''s developer surface includes engineering blog, documentation, API reference, support, changelog, authentication, and 17 more developer resources.'
random_paper: 10
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 20.4
      score: 13.1
      weight: 0.15
    base: 38.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 37.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mambu/mambu-2026-07-25T230014.png
security:
- kind: authentication
  name: Mambu Authentication
  slug: mambu-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Mambu Domain Security
  slug: mambu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mambu
tags:
- Company
- Fintech
- Banking
- Core Banking
- Lending
- Deposits
- Payments
- Software-as-a-Service
- Embedded Finance
- Banking as a Service
website: https://www.mambu.com/
---
