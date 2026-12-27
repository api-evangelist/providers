---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: DataCite Agentic Access
  operation_count: 42
  slug: datacite-agentic-access
  summary_line: 42 operations · 14 acting
api_count: 2
apis:
- description: 'An alternative query interface for DOI metadata retrieval using the GraphQL query language. Currently supports queries only (no mutations or subscriptions). Publicly accessible without authentication '
  name: DataCite GraphQL API
  slug: datacite-graphql-api
- description: Tracks mentions, citations, and scholarly events related to registered DOIs. Enables discovery of how research outputs are referenced and linked across the scholarly web.
  name: DataCite Event Data API
  slug: datacite-event-data-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  conformant_ops: 3
  description: Activities
  name: DataCite Activities API
  slug: datacite-activities-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  conformant_ops: 1
  description: Client Prefixes
  name: DataCite Client Prefixes API
  slug: datacite-client-prefixes-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  conformant_ops: 1
  description: Clients
  name: DataCite Clients API
  slug: datacite-clients-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  description: Events
  name: DataCite Events API
  slug: datacite-events-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  description: Heartbeat
  name: DataCite Heartbeat API
  slug: datacite-heartbeat-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  conformant_ops: 0
  description: Prefixes
  name: DataCite Prefixes API
  slug: datacite-prefixes-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  conformant_ops: 1
  description: Provider Prefixes
  name: DataCite Provider Prefixes API
  slug: datacite-provider-prefixes-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  conformant_ops: 0
  description: Providers
  name: DataCite Providers API
  slug: datacite-providers-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  description: The publishers API from DataCite — 2 operation(s) for publishers.
  name: DataCite Publishers API
  slug: datacite-publishers-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  description: The report_types API from DataCite — 1 operation(s) for report_types.
  name: DataCite Report Types API
  slug: datacite-report-types-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  conformant_ops: 2
  description: Reports
  name: DataCite Reports API
  slug: datacite-reports-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  description: The repositories API from DataCite — 2 operation(s) for repositories.
  name: DataCite Repositories API
  slug: datacite-repositories-api
- baseURL: https://api.datacite.org
  baseurl_source: declared
  description: The status API from DataCite — 1 operation(s) for status.
  name: DataCite Status API
  slug: datacite-status-api
- baseURL: https://api.datacite.org/graphql
  baseurl_source: declared
  conformant_ops: 1
  description: DOIs
  name: DataCite Dois API
  slug: datacite-dois-api
artifact_total: 39
collections:
- collection_type: open
  name: REST activities API
  slug: open-datacite-activities-api
- collection_type: open
  name: REST activities client-prefixes API
  slug: open-datacite-client-prefixes-api
- collection_type: open
  name: REST activities clients API
  slug: open-datacite-clients-api
- collection_type: open
  name: REST activities dois API
  slug: open-datacite-dois-api
- collection_type: open
  name: REST activities events API
  slug: open-datacite-events-api
- collection_type: open
  name: REST activities heartbeat API
  slug: open-datacite-heartbeat-api
- collection_type: open
  name: REST activities prefixes API
  slug: open-datacite-prefixes-api
- collection_type: open
  name: REST activities provider-prefixes API
  slug: open-datacite-provider-prefixes-api
- collection_type: open
  name: REST activities providers API
  slug: open-datacite-providers-api
- collection_type: open
  name: REST activities publishers API
  slug: open-datacite-publishers-api
- collection_type: open
  name: REST activities report_types API
  slug: open-datacite-report-types-api
- collection_type: open
  name: REST activities reports API
  slug: open-datacite-reports-api
- collection_type: open
  name: REST activities repositories API
  slug: open-datacite-repositories-api
- collection_type: open
  name: REST activities status API
  slug: open-datacite-status-api
common:
- group: other
  href: https://artifacts.apis.io/datacite/capabilities/datacite-capability-edges.yml
  title: DataCite Business Capability Map
  type: CapabilityMap
  url: capabilities/datacite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/datacite/agentic-access/datacite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datacite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/datacite/security/datacite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datacite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/datacite/authentication/datacite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datacite-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://datacite.org
- group: docs
  title: ''
  type: Documentation
  url: https://support.datacite.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datacite
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/datacite/
- group: company
  title: ''
  type: Blog
  url: https://datacite.org/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://datacite.org/fees/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datacite.org/
- group: other
  title: ''
  type: X
  url: https://x.com/DataCite
- group: other
  title: ''
  type: BestPractices
  url: https://support.datacite.org/docs/best-practices-for-integrators
- group: other
  title: ''
  type: UpcomingChanges
  url: https://support.datacite.org/docs/upcoming-changes
- group: design
  href: https://artifacts.apis.io/datacite/json-ld/datacite-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/datacite-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/datacite/plans/datacite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datacite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datacite/rate-limits/datacite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datacite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datacite/finops/datacite-finops.yml
  title: ''
  type: FinOps
  url: finops/datacite-finops.yml
created: '2026-06-12'
description: DataCite is a leading global non-profit organization that provides DOI (Digital Object Identifier) registration and persistent identifier services for research outputs, enabling researchers to cite, discover, and access scholarly data. DataCite maintains a REST API for minting and managing DOIs, querying metadata records, and accessing the global research data graph. Membership-based access allows institutions to register DOIs through APIs and the Fabrica web interface, while public metadata retrieval is freely available to anyone. DataCite also offers a GraphQL API, a legacy Metadata Store (MDS) API, usage statistics via its Usage Reports API, and scholarly event tracking via the Event Data API.
finops:
- has_sources: false
  method: generated
  name: DataCite Finops
  primary_unit: ''
  service_category: ''
  slug: datacite-finops
  template: true
graphqls:
- description: The DataCite GraphQL API provides a flexible query interface for retrieving DOI metadata and the broader research knowledge graph. It exposes the full DataCite metadata model through a typed schema, e
  name: DataCite GraphQL API
  slug: datacite-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datacite.png
jsonld:
- class_count: 32
  name: Datacite Context
  property_count: 9
  slug: datacite-context
layout: provider
modified: '2026-06-12'
name: DataCite
nav: Providers
network: true
overview: 'DataCite publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Activities API, Client Prefixes API, Clients API, and 13 more. Tagged areas include DOI, Persistent Identifiers, Scholarly Metadata, Research Data, and Open Science.


  The DataCite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DataCite''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: DataCite Plans Pricing
  plan_count: 6
  slug: datacite-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: DataCite Rate Limits
  slug: datacite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: DataCite API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 6
    warn: 4
  slug: datacite-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 18.4
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 64.8
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/datacite/datacite-2026-06-20T175634.png
security:
- kind: authentication
  name: DataCite Authentication
  slug: datacite-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: DataCite Domain Security
  slug: datacite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datacite
tags:
- DOI
- Persistent Identifiers
- Scholarly Metadata
- Research Data
- Open Science
- Linked Data
- DataCite
- OAI-PMH
website: https://datacite.org
---
