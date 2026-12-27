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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The SysTrack API provides programmatic REST access to SysTrack data on a cloud tenant or on-premises installation — enumerating groups, listing the systems within a group, retrieving sensor data for a
  name: SysTrack API
  slug: systrack-api
- description: The Ingest API lets SysTrack cloud customers import external user and device attributes from CSV files — department, asset tag, purchase date, employee ID and other business-owned fields — and surface
  name: SysTrack Ingest API
  slug: systrack-ingest-api
artifact_total: 7
asyncapis:
- description: ''
  name: Lakeside Software Webhooks
  slug: lakeside-software-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.lakesidesoftware.com/feed/
- group: auth
  href: https://artifacts.apis.io/lakeside-software/security/lakeside-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lakeside-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lakesidesoftware.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.lakesidesoftware.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.lakesidesoftware.com/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.lakesidesoftware.com/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.lakesidesoftware.com/docs/systrack-api-1
- group: operate
  title: ''
  type: Support
  url: https://documentation.lakesidesoftware.com/docs/contact-lakeside-support
- group: company
  title: ''
  type: Blog
  url: https://www.lakesidesoftware.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://www.lakesidesoftware.com/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lakesidesoftware.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lakesidesoftware.com/privacy-statement/
- group: auth
  href: https://artifacts.apis.io/lakeside-software/security/lakeside-software-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lakeside-software-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lakeside-software/conformance/lakeside-software-conformance.yml
  title: ''
  type: Compliance
  url: conformance/lakeside-software-conformance.yml
- group: design
  href: https://artifacts.apis.io/lakeside-software/conformance/lakeside-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lakeside-software-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lakeside-software/mcp/lakeside-software-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lakeside-software-mcp.yml
- group: design
  href: https://artifacts.apis.io/lakeside-software/asyncapi/lakeside-software-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lakeside-software-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/lakeside-software/authentication/lakeside-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lakeside-software-authentication.yml
- group: design
  href: https://artifacts.apis.io/lakeside-software/conventions/lakeside-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lakeside-software-conventions.yml
- group: design
  href: https://artifacts.apis.io/lakeside-software/lifecycle/lakeside-software-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lakeside-software-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lakeside-software/lifecycle/lakeside-software-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lakeside-software-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lakeside-software/changelog/lakeside-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lakeside-software-changelog.yml
- group: agent
  href: https://artifacts.apis.io/lakeside-software/llms/lakeside-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lakeside-software-llms.txt
- group: build
  href: https://artifacts.apis.io/lakeside-software/packages/lakeside-software-packages.yml
  title: ''
  type: Packages
  url: packages/lakeside-software-packages.yml
- group: commercial
  href: https://artifacts.apis.io/lakeside-software/terms/lakeside-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lakeside-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lakeside-software/privacy/lakeside-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lakeside-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lakeside-software/eligibility/lakeside-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lakeside-software-eligibility.yml
created: '2026-07-17'
description: Lakeside Software builds SysTrack, a digital employee experience (DEX) platform that instruments Windows, macOS, Linux, Android and virtual endpoints with a local agent to collect high-frequency telemetry on device health, application performance, resource contention and end-user sentiment. SysTrack is delivered as a SaaS cloud tenant and as an on-premises deployment, and exposes programmatic access through the SysTrack API (groups, systems, sensors, automations and an audit trail), a legacy Data API, and an Ingest API for importing external user and device attributes from CSV. The platform ships webhook notifications for sensor, anomaly and data-egress events with HMAC-SHA256 signed-secret verification, a Power BI connector, and SysTrack AI — which exposes a DEX Analytics MCP Server alongside A2A, Microsoft Teams and voice channels for agentic and natural-language access to endpoint analytics. Lakeside Software is a portfolio company of Insight Partners.
image: https://www.lakesidesoftware.com/wp-content/uploads/2025/09/16x9_Lakeside_Logo_Newsroom.png
layout: provider
mcp_servers:
- description: Lakeside publishes an MCP server as part of the SysTrack AI add-on package — referred to in the documentation as the SysTrack DEX Analytics MCP Server and the SysTrack AI MCP Server. It exposes SysTra
  name: SysTrack DEX Analytics MCP Server
  slug: systrack-dex-analytics-mcp-server
modified: '2026-10-06'
name: Lakeside Software
nav: Providers
network: true
overview: 'Lakeside Software is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Employee Experience, Endpoint Monitoring, IT Operations, and Observability.


  The Lakeside Software catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Lakeside Software''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 20 more developer resources.'
random_paper: 34
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 44.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.78
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 71.7
    operational_transparency: 28.6
  previous_composite: 45.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lakeside-software/lakeside-software-2026-07-25T224431.png
security:
- kind: authentication
  name: Lakeside Software Authentication
  slug: lakeside-software-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: Lakeside Software Domain Security
  slug: lakeside-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lakeside Software Trust Center
  slug: lakeside-software-trust-center
  summary_line: ISO/IEC 27001:2022, SOC 2 Type 2
slug: lakeside-software
tags:
- Company
- Digital Employee Experience
- Endpoint Monitoring
- IT Operations
- Observability
- Device Management
- End User Computing
- Analytics
- Virtual Desktop
- ITSM
website: https://www.lakesidesoftware.com/
---
