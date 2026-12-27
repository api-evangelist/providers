---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://www.vertica.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.rocketsoftware.com/en-us/products/vertica?o=vert — a different registrable domain (vertica.com -> rocketsoftware.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bound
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
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 1
  name: Vertica Agentic Access
  operation_count: 2
  slug: vertica-agentic-access
  summary_line: 2 operations · 1 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Agent-backed REST API used by Vertica Management Console for monitoring, provisioning, and managing Vertica databases and clusters. Returns JSON responses for node, database, and cluster operations.
  name: Vertica Management Console REST API
  slug: management-console-api
- baseURL: https://<node-host>:5554
  baseurl_source: declared
  description: The Health API from Vertica — 1 operation(s) for health.
  name: Vertica Health API
  slug: vertica-health-api
- baseURL: https://<node-host>:5554
  baseurl_source: declared
  description: The Lifecycle API from Vertica — 1 operation(s) for lifecycle.
  name: Vertica Lifecycle API
  slug: vertica-lifecycle-api
artifact_total: 10
collections:
- collection_type: open
  name: Vertica Node Management Agent (NMA) Health API
  slug: open-vertica-health-api
- collection_type: open
  name: Vertica Node Management Agent (NMA) Health Lifecycle API
  slug: open-vertica-lifecycle-api
- collection_type: open
  name: Vertica Node Management Agent (NMA) API
  slug: open-vertica
common:
- group: agent
  href: https://artifacts.apis.io/vertica/agentic-access/vertica-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vertica-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vertica/security/vertica-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vertica-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vertica/authentication/vertica-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vertica-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/vertica-co
- group: company
  title: ''
  type: Website
  url: https://www.vertica.com
- group: other
  title: ''
  type: Product Page
  url: https://www.opentext.com/products/analytics-database
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vertica.com/
- group: operate
  title: ''
  type: Community Edition
  url: https://docs.vertica.com/latest/en/getting-started/community-edition-ce/
- group: operate
  title: ''
  type: Community
  url: https://community.opentext.com/data-analytics/analytics-db
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vertica
- group: build
  title: ''
  type: GitHub vcluster
  url: https://github.com/vertica/vcluster
- group: operate
  title: ''
  type: Support
  url: https://www.opentext.com/support
- group: other
  title: ''
  type: Parent Company
  url: https://www.opentext.com/
created: '2026-05-11'
description: Vertica (now branded OpenText Analytics Database) is a high-performance, columnar, MPP analytics database designed for petabyte-scale data warehousing, data lakehouse, and advanced analytics workloads across on-premises, cloud, and Kubernetes deployments. The platform delivers in-database machine learning, geospatial and time-series analytics, separation of storage and compute, and broad SQL compatibility. Vertica exposes a REST API via the Node Management Agent (NMA) for programmatic cluster and database operations authenticated with mutual TLS.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vertica.png
layout: provider
modified: '2026-05-11'
name: Vertica
nav: Providers
network: true
overview: 'Vertica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Health API, Lifecycle API, and 1 more. Tagged areas include Database, Analytics Database, Data Warehouse, Data Lakehouse, and Columnar Database.


  The Vertica catalog on APIs.io includes 1 Spectral governance ruleset.


  Vertica''s developer surface includes authentication, documentation, support, and 10 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Vertica API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: vertica-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vertica/vertica-2026-06-20T200949.png
security:
- kind: authentication
  name: Vertica Authentication
  slug: vertica-authentication
  summary_line: mutualTLS · 1 scheme
- kind: domain-security
  name: Vertica Domain Security
  slug: vertica-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vertica
tags:
- Database
- Analytics Database
- Data Warehouse
- Data Lakehouse
- Columnar Database
- MPP
- In-Database Machine Learning
- SQL
website: https://www.vertica.com
---
