---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 0
  name: Commanders Act Agentic Access
  operation_count: 145
  slug: commanders-act-agentic-access
  summary_line: 145 operations · 73 acting
api_count: 1
apis:
- description: Server-side event collection API (version 2.0) that accepts single events and batches of events at collect.commander1.com, authenticated with a site id and source key.
  name: Commanders Act HTTP Tracking API
  slug: http-tracking-api
- description: Bulk import API for offline conversions and the product catalog under api.commander1.com/v2/{siteId}.
  name: Commanders Act Conversions and Product Catalog API
  slug: conversions-api
- description: API to import CRM user data into the Commanders Act platform.
  name: Commanders Act CRM Users API
  slug: users-api
- description: GitBook-hosted remote MCP server that lets agents search and read the Commanders Act documentation (documentation search tools only, not platform operations).
  name: Commanders Act Documentation MCP Server
  slug: docs-mcp
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: <object-description schemaRef="#/components/schemas/AdminActivityLogs" />
  name: Commanders Act Admin Activity Logs API
  slug: commanders-act-adminactivitylogs-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: <object-description schemaRef="#/components/schemas/AdminBillingCategories" />
  name: Commanders Act Admin Billing Categories API
  slug: commanders-act-adminbillingcategories-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: <object-description schemaRef="#/components/schemas/AdminBillingFeatures" />
  name: Commanders Act Admin Billing Features API
  slug: commanders-act-adminbillingfeatures-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: <object-description schemaRef="#/components/schemas/AdminBillings" />
  name: Commanders Act Admin Billings API
  slug: commanders-act-adminbillings-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: <object-description schemaRef="#/components/schemas/AdminBillingSubscriptionPeriods" />
  name: Commanders Act Admin Billing Subscription Periods API
  slug: commanders-act-adminbillingsubscriptionperiods-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Cleansing transformations API from Commanders Act — 2 operation(s) for cleansing transformations.
  name: Commanders Act Cleansing transformations API
  slug: commanders-act-cleansing-transformations-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Consent Analysis API from Commanders Act — 1 operation(s) for consent analysis.
  name: Commanders Act Consent Analysis API
  slug: commanders-act-consent-analysis-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Cookie Scanner API from Commanders Act — 10 operation(s) for cookie scanner.
  name: Commanders Act Cookie Scanner API
  slug: commanders-act-cookie-scanner-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Destinations API from Commanders Act — 4 operation(s) for destinations.
  name: Commanders Act Destinations API
  slug: commanders-act-destinations-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Event Delivery API from Commanders Act — 4 operation(s) for event delivery.
  name: Commanders Act Event Delivery API
  slug: commanders-act-event-delivery-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Event enrichments API from Commanders Act — 2 operation(s) for event enrichments.
  name: Commanders Act Event enrichments API
  slug: commanders-act-event-enrichments-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Event Specification API from Commanders Act — 1 operation(s) for event specification.
  name: Commanders Act Event Specification API
  slug: commanders-act-event-specification-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Live Report Builder API from Commanders Act — 3 operation(s) for live report builder.
  name: Commanders Act Live Report Builder API
  slug: commanders-act-live-report-builder-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Mix collect redirect rules API from Commanders Act — 2 operation(s) for mix collect redirect rules.
  name: Commanders Act Mix collect redirect rules API
  slug: commanders-act-mix-collect-redirect-rules-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Monitoring API from Commanders Act — 5 operation(s) for monitoring.
  name: Commanders Act Monitoring API
  slug: commanders-act-monitoring-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: <object-description schemaRef="#/components/schemas/PlatformGatewayConfigurations" />
  name: Commanders Act Platform Gateway Configurations API
  slug: commanders-act-platformgatewayconfigurations-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The PlatformIntegrations API from Commanders Act — 1 operation(s) for platformintegrations.
  name: Commanders Act Platform Integrations API
  slug: commanders-act-platformintegrations-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The PlatformStorageSettings API from Commanders Act — 1 operation(s) for platformstoragesettings.
  name: Commanders Act Platform Storage Settings API
  slug: commanders-act-platformstoragesettings-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Segments API from Commanders Act — 1 operation(s) for segments.
  name: Commanders Act Segments API
  slug: commanders-act-segments-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Server-side Containers V1 (deprecated) API from Commanders Act — 6 operation(s) for server-side containers v1 (deprecated).
  name: Commanders Act Server-side Containers V1 (deprecated) API
  slug: commanders-act-server-side-containers-v1-deprecated-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Server-side Containers V1 Variables (deprecated) API from Commanders Act — 6 operation(s) for server-side containers v1 variables (deprecated).
  name: Commanders Act Server-side Containers V1 Variables (deprecated) API
  slug: commanders-act-server-side-containers-v1-variables-deprecated-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Sources API from Commanders Act — 4 operation(s) for sources.
  name: Commanders Act Sources API
  slug: commanders-act-sources-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Sources Data Quality API from Commanders Act — 1 operation(s) for sources data quality.
  name: Commanders Act Sources Data Quality API
  slug: commanders-act-sources-data-quality-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Storage Settings API from Commanders Act — 2 operation(s) for storage settings.
  name: Commanders Act Storage Settings API
  slug: commanders-act-storage-settings-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Users API from Commanders Act — 2 operation(s) for users.
  name: Commanders Act Users API
  slug: commanders-act-users-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Web Containers API from Commanders Act — 11 operation(s) for web containers.
  name: Commanders Act Web Containers API
  slug: commanders-act-web-containers-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: The Web Containers Variables API from Commanders Act — 6 operation(s) for web containers variables.
  name: Commanders Act Web Containers Variables API
  slug: commanders-act-web-containers-variables-api
- baseURL: https://api.commander1.com/v2/{siteId}
  baseurl_source: declared
  description: <object-description schemaRef="#/components/schemas/AdminWorkspace" />
  name: Commanders Act Workspaces API
  slug: commanders-act-workspaces-api
artifact_total: 42
common:
- group: other
  href: https://artifacts.apis.io/commanders-act/capabilities/commanders-act-capability-edges.yml
  title: Commanders Act Business Capability Map
  type: CapabilityMap
  url: capabilities/commanders-act-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/commanders-act/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/commanders-act/agentic-access/commanders-act-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/commanders-act-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/commanders-act/rate-limits/commanders-act-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commanders-act-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/commanders-act/rules/commanders-act-rules.yml
  title: ''
  type: Spectral
  url: rules/commanders-act-rules.yml
- group: design
  href: https://artifacts.apis.io/commanders-act/json-ld/commanders-act-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commanders-act-context.jsonld
- group: design
  href: https://artifacts.apis.io/commanders-act/vocabulary/commanders-act-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commanders-act-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/commanders-act/data-model/commanders-act-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commanders-act-data-model.yml
- group: operate
  href: https://artifacts.apis.io/commanders-act/changelog/commanders-act-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/commanders-act-changelog.yml
- group: design
  href: https://artifacts.apis.io/commanders-act/conventions/commanders-act-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commanders-act-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://doc.commandersact.com/features/sources/sources-catalog/server/http-tracking-api/http-tracking-api1_0
- group: design
  href: https://artifacts.apis.io/commanders-act/lifecycle/commanders-act-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commanders-act-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commanders-act/errors/commanders-act-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commanders-act-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commanders-act/conformance/commanders-act-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commanders-act-conformance.yml
- group: agent
  href: https://artifacts.apis.io/commanders-act/llms/commanders-act-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commanders-act-llms.txt
- group: agent
  href: https://artifacts.apis.io/commanders-act/mcp/commanders-act-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commanders-act-mcp.yml
- group: agent
  href: https://artifacts.apis.io/commanders-act/well-known/commanders-act-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commanders-act-well-known.yml
- group: other
  href: https://artifacts.apis.io/commanders-act/hosts/commanders-act-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commanders-act-hosts.yml
- group: build
  href: https://artifacts.apis.io/commanders-act/integrations/commanders-act-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commanders-act-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commanders-act/vendors/commanders-act-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commanders-act-vendors.yml
- group: build
  href: https://artifacts.apis.io/commanders-act/packages/commanders-act-packages.yml
  title: ''
  type: Packages
  url: packages/commanders-act-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.commandersact.com/resources/product-sheets/security/
- group: build
  title: ''
  type: SDKs
  url: https://www.commandersact.com/it/enterprise-tag-manager/data-governance/sdk/
- group: auth
  href: https://artifacts.apis.io/commanders-act/authentication/commanders-act-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commanders-act-authentication.yml
- group: auth
  href: https://artifacts.apis.io/commanders-act/security/commanders-act-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commanders-act-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.commandersact.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.commandersact.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.commandersact.com/developers/tracking-and-integrations
- group: docs
  title: ''
  type: APIReference
  url: https://commandersact.github.io/api_doc/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.commandersact.com/getting-started/concepts
- group: operate
  title: ''
  type: ChangeLog
  url: https://doc.commandersact.com/platform-updates/releases-notes
- group: start
  title: ''
  type: Login
  url: https://app.commandersact.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commandersact.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.commandersact.com/en/company/news/
- group: operate
  title: ''
  type: Support
  url: https://support.commandersact.com/
- group: operate
  title: ''
  type: Community
  url: https://community.commandersact.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CommandersAct
- group: operate
  title: ''
  type: StatusPage
  url: https://status.commandersact.com/
created: '2026-11-24'
description: Commanders Act is a French customer data and privacy platform (Commanders Act X) combining tag management (TagCommander), server-side tracking, consent management (TrustCommander), a CDP with segments and destinations, and conversion APIs. Developers integrate through the Config API (api.commander1.com, OpenAPI 3.0), the HTTP Tracking API (collect.commander1.com), the Conversions and Product Catalog bulk APIs, the CRM users import API, web and mobile SDKs, and a GitBook documentation site that also exposes a documentation MCP server.
image: https://commandersact.github.io/api_doc/static/img/ca-logo.png
jsonld:
- class_count: 65
  name: Commanders Act Context
  property_count: 264
  slug: commanders-act-context
layout: provider
mcp_servers:
- description: Remote MCP server at doc.commandersact.com; 4 tools listed.
  name: Commanders Act MCP
  slug: commanders-act-mcp
modified: '2026-11-24'
name: Commanders Act
nav: Providers
network: true
overview: 'Commanders Act publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Admin Activity Logs API, Admin Billing Categories API, Admin Billing Features API, and 29 more. Tagged areas include Company, Tag Management, Customer Data Platform, Consent Management, and Server-Side Tracking.


  The Commanders Act catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Commanders Act''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: Commanders Act Plans Pricing
  plan_count: 0
  slug: commanders-act-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: Commanders Act Rate Limits
  slug: commanders-act-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Commanders Act API Rules
  rule_count: 66
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 15
  slug: commanders-act-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 53.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.34
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 57.6
    discoverability: 76.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Commanders Act Authentication
  slug: commanders-act-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Commanders Act Domain Security
  slug: commanders-act-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: commanders-act-create-destination
  slug: commanders-act-create-destination
  url: https://artifacts.apis.io/commanders-act/skills/commanders-act-create-destination.md
- name: commanders-act-monitor-event-delivery
  slug: commanders-act-monitor-event-delivery
  url: https://artifacts.apis.io/commanders-act/skills/commanders-act-monitor-event-delivery.md
slug: commanders-act
tags:
- Company
- Tag Management
- Customer Data Platform
- Consent Management
- Server-Side Tracking
- Marketing
- Analytics
- Privacy
website: https://www.commandersact.com/
---
