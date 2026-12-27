---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  - '{''url'': ''http://www.opower.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.oracle.com/industries/utilities/opower-energy-efficiency/ — a different registrable domain (opower.com -> oracle.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RESTful API for viewing and managing Opower customer, utility-account, usage, billing, disaggregation, neighbor-comparison, tips, threshold and notification data. HTTP/REST with JSON, OAuth 2.0 client
  name: Oracle Utilities Opower REST API (Digital Self Service - Energy Management)
  slug: oracle-utilities-opower-rest-api-digital-self-service-energy-management
- description: GraphQL API delivered through the Oracle Utilities Opower Integration Hub for querying Opower platform data. OAuth 2.0 secured.
  name: Oracle Utilities Opower GraphQL API (Integration Hub)
  slug: oracle-utilities-opower-graphql-api-integration-hub
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: http://www.opower.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oracle.com/en/industries/utilities/opower-platform/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/en/industries/energy-water/digital-self-service/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oracle.com/en/industries/energy-water/digital-self-service/restapi/rest-endpoints.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oracle.com/en/industries/energy-water/digital-self-service/restapi/QuickStart.html
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.oracle.com/en/cloud/saas/readiness/energy-and-water-all.html
- group: operate
  href: https://artifacts.apis.io/opower/changelog/opower-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/opower-changelog.yml
- group: auth
  href: https://artifacts.apis.io/opower/authentication/opower-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opower-authentication.yml
- group: design
  href: https://artifacts.apis.io/opower/conventions/opower-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opower-conventions.yml
- group: design
  href: https://artifacts.apis.io/opower/errors/opower-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opower-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opower/lifecycle/opower-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opower-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/opower/sandbox/opower-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/opower-sandbox.yml
- group: design
  href: https://artifacts.apis.io/opower/conformance/opower-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opower-conformance.yml
- group: design
  href: https://artifacts.apis.io/opower/data-model/opower-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opower-data-model.yml
- group: agent
  href: https://artifacts.apis.io/opower/mcp/opower-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/opower-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opower/llms/opower-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opower-llms.txt
- group: auth
  href: https://artifacts.apis.io/opower/security/opower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opower-domain-security.yml
created: '2026-07-17'
description: Opower is a customer engagement and energy efficiency cloud platform for utilities, now delivered as Oracle Utilities Opower after Oracle acquired the company in 2016. The platform analyzes hundreds of billions of smart-meter reads to power home energy reports, bill forecasting and comparison, usage disaggregation, neighbor comparisons, personalized tips, high-bill alerts and thresholds, and multi-channel customer notifications for utilities such as PG&E, Exelon and National Grid. For developers, Oracle Utilities Opower exposes a RESTful Digital Self Service - Energy Management API and an Integration Hub GraphQL API, both secured with OAuth 2.0 client-credentials, letting utilities integrate customer, utility-account, usage, billing, disaggregation, and notification data into their own digital self-service channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opower.png
layout: provider
modified: '2026-07-20'
name: OPOWER
nav: Providers
network: true
overview: 'OPOWER is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Utilities, Energy Efficiency, and Customer Engagement.


  OPOWER''s developer surface includes documentation, API reference, getting-started guide, support, changelog, authentication, sandbox, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 13.2
      score: 11.4
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 23.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/opower/opower-2026-08-07T190736.png
security:
- kind: authentication
  name: OPOWER Authentication
  slug: opower-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: OPOWER Domain Security
  slug: opower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opower
tags:
- Company
- Energy
- Utilities
- Energy Efficiency
- Customer Engagement
- Smart Meter
- Usage Data
- Oracle
website: http://www.opower.com
---
