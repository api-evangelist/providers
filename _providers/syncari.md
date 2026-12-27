---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for embedding and automating Syncari. Covers instance provisioning, synapse create/test/activate, entity and field pipeline authoring, validation and publishing, Quick Start install, schema (
  name: Syncari Embed API
  slug: syncari-embed-api
- description: Hosted remote MCP server that connects Claude (web and desktop) and ChatGPT to a customer's unified Syncari data. Documented capabilities include listing the datasets in an instance, running analytica
  name: Syncari MCP Server
  slug: syncari-mcp-server
artifact_total: 10
asyncapis:
- description: ''
  name: Syncari Notifications Webhooks
  slug: syncari-notifications-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://syncari.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/syncari/security/syncari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syncari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syncari.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.syncari.com/hc/en-us/sections/4417407653012-Get-Started-Syncari-API
- group: docs
  title: ''
  type: APIReference
  url: https://support.syncari.com/hc/en-us/sections/18707940523028-API-Reference
- group: start
  title: ''
  type: GettingStarted
  url: https://support.syncari.com/hc/en-us/articles/18707752819476-Sending-Your-First-Syncari-Embed-Request
- group: operate
  title: ''
  type: Support
  url: https://support.syncari.com/
- group: company
  title: ''
  type: Blog
  url: https://syncari.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://syncari.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://syncari.com/trial/
- group: start
  title: ''
  type: Login
  url: https://app.syncari.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syncari.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syncari.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.syncari.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.syncari.com/hc/en-us/sections/46253295331092-2026-Release-Notes
- group: auth
  title: ''
  type: Compliance
  url: https://syncari.com/security-overview/
- group: auth
  title: ''
  type: TrustCenter
  url: https://syncari.com/product/security/
- group: auth
  href: https://artifacts.apis.io/syncari/security/syncari-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/syncari-trust-center.yml
- group: build
  href: https://artifacts.apis.io/syncari/packages/syncari-packages.yml
  title: ''
  type: SDKs
  url: packages/syncari-packages.yml
- group: build
  href: https://artifacts.apis.io/syncari/packages/syncari-packages.yml
  title: ''
  type: Packages
  url: packages/syncari-packages.yml
- group: agent
  href: https://artifacts.apis.io/syncari/mcp/syncari-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/syncari-mcp.yml
- group: agent
  href: https://artifacts.apis.io/syncari/llms/syncari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syncari-llms.txt
- group: agent
  href: https://artifacts.apis.io/syncari/well-known/syncari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syncari-well-known.yml
- group: auth
  href: https://artifacts.apis.io/syncari/authentication/syncari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syncari-authentication.yml
- group: auth
  href: https://artifacts.apis.io/syncari/scopes/syncari-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/syncari-scopes.yml
- group: design
  href: https://artifacts.apis.io/syncari/conventions/syncari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/syncari-conventions.yml
- group: design
  href: https://artifacts.apis.io/syncari/lifecycle/syncari-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/syncari-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/syncari/conformance/syncari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/syncari-conformance.yml
- group: design
  href: https://artifacts.apis.io/syncari/errors/syncari-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/syncari-problem-types.yml
- group: design
  href: https://artifacts.apis.io/syncari/data-model/syncari-data-model.yml
  title: ''
  type: DataModel
  url: data-model/syncari-data-model.yml
- group: operate
  href: https://artifacts.apis.io/syncari/changelog/syncari-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/syncari-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/syncari/plans/syncari-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syncari-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/syncari/rate-limits/syncari-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/syncari-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/syncari/asyncapi/syncari-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/syncari-notifications-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/syncari/terms/syncari-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/syncari-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/syncari/privacy/syncari-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/syncari-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/syncari/compliance/syncari-compliance.yml
  title: ''
  type: Attestations
  url: compliance/syncari-compliance.yml
- group: other
  href: https://artifacts.apis.io/syncari/eligibility/syncari-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/syncari-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/syncari/data-license/syncari-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/syncari-data-license.yml
created: '2026-08-29'
description: 'Syncari is an agentic master data management (MDM) and data unification platform that syncs, cleans, governs and activates business data across CRM, marketing, finance, support and warehouse systems from a single unified data model. Its multidirectional stateful sync engine connects 50+ prebuilt "Synapse" connectors plus a Python custom connector SDK, and orchestrates data through no-code entity and field pipelines, schema studio, merge/dedupe, reference datasets and insights. Syncari exposes two public developer surfaces: the Syncari Embed REST API (https://api.syncari.com/api/v1) for programmatically provisioning instances, synapses, pipelines, entities, datasets, users and roles inside an embedding product, and a hosted remote MCP server at https://mcp.syncari.com/mcp that lets Claude and ChatGPT query a customer''s unified data and trigger Syncari actions over OAuth.'
finops:
- has_sources: true
  method: derived
  name: Syncari Finops
  primary_unit: ''
  service_category: ''
  slug: syncari-finops
  template: true
image: https://syncari.com/wp-content/themes/syncaroo/img/syncari.svg
layout: provider
mcp_servers:
- description: Syncari publishes a first-party hosted remote MCP server that exposes a customer's unified Syncari data and actions to MCP clients. Syncari documents setup for Anthropic Claude (web and desktop, Pro/M
  name: Syncari MCP Server
  slug: syncari-mcp-server
modified: '2026-10-06'
name: Syncari
nav: Providers
network: true
overview: 'Syncari is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Master Data Management, Data Unification, Data Integration, and iPaaS.


  The Syncari catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Syncari''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Syncari Plans Pricing
  plan_count: 1
  slug: syncari-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Syncari Rate Limits
  slug: syncari-rate-limits
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 53.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.65
  coverage:
    artifact_dirs: 30
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 56.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syncari/syncari-2026-09-02T161452.png
security:
- kind: authentication
  name: Syncari Authentication
  slug: syncari-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Syncari Domain Security
  slug: syncari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Syncari Trust Center
  slug: syncari-trust-center
  summary_line: SOC 2 Type II, HIPAA, GDPR, CCPA, Standard Contractual Clauses (SCCs), EU-US Privacy Shield, GLBA
slug: syncari
tags:
- Company
- Master Data Management
- Data Unification
- Data Integration
- iPaaS
- Data Quality
- Data Governance
- Embedded Integration
- MCP
- Agent-Native
- Revenue Operations
- Data Synchronization
website: https://syncari.com/
---
