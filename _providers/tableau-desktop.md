---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Tableau Desktop Agentic Access
  operation_count: 25
  slug: tableau-desktop-agentic-access
  summary_line: 25 operations · 15 acting
api_count: 12
apis:
- description: Build dashboard extensions that enable users to interact with data from other applications directly in Tableau dashboards.
  name: Tableau Extensions API
  slug: extensions-api
- description: Create, read, update, and delete data in .hyper files for use in Tableau Desktop and Server with high-performance data extract capabilities.
  name: Tableau Hyper API
  slug: hyper-api
- description: Embed Tableau visualizations into web applications using modern web components with v3 of the Embedding API.
  name: Tableau Embedding API
  slug: embedding-api
- description: Discover and query metadata about Tableau content using GraphQL, including workbooks, data sources, flows, and lineage information.
  name: Tableau Metadata API
  slug: metadata-api
- description: Python library that provides a convenient wrapper for the Tableau Server REST API for automation and integration workflows.
  name: Tableau Server Client (Python)
  slug: server-client-python
- baseURL: https://tableau-server/api/3.22
  baseurl_source: declared
  description: Sign in and sign out operations.
  name: Tableau Desktop Authentication API
  slug: tableau-desktop-authentication-api
- baseURL: https://tableau-server/api/3.22
  baseurl_source: declared
  description: Manage and refresh published data sources.
  name: Tableau Desktop Data Sources API
  slug: tableau-desktop-data-sources-api
- baseURL: https://tableau-server/api/3.22
  baseurl_source: declared
  description: Manage projects on a site.
  name: Tableau Desktop Projects API
  slug: tableau-desktop-projects-api
- baseURL: https://tableau-server/api/3.22
  baseurl_source: declared
  conformant_ops: 0
  description: Server information.
  name: Tableau Desktop Server API
  slug: tableau-desktop-server-api
- baseURL: https://tableau-server/api/3.22
  baseurl_source: declared
  description: Manage Tableau sites.
  name: Tableau Desktop Sites API
  slug: tableau-desktop-sites-api
- baseURL: https://tableau-server/api/3.22
  baseurl_source: declared
  description: Manage users on a site.
  name: Tableau Desktop Users API
  slug: tableau-desktop-users-api
- baseURL: https://tableau-server/api/3.22
  baseurl_source: declared
  description: Manage and download workbooks.
  name: Tableau Desktop Workbooks API
  slug: tableau-desktop-workbooks-api
artifact_total: 45
collections:
- collection_type: open
  name: Tableau REST Authentication API
  slug: open-tableau-desktop-authentication-api
- collection_type: open
  name: Tableau REST Authentication Data Sources API
  slug: open-tableau-desktop-data-sources-api
- collection_type: open
  name: Tableau REST Authentication Projects API
  slug: open-tableau-desktop-projects-api
- collection_type: open
  name: Tableau REST Authentication Server API
  slug: open-tableau-desktop-server-api
- collection_type: open
  name: Tableau REST Authentication Sites API
  slug: open-tableau-desktop-sites-api
- collection_type: open
  name: Tableau REST Authentication Users API
  slug: open-tableau-desktop-users-api
- collection_type: open
  name: Tableau REST Authentication Workbooks API
  slug: open-tableau-desktop-workbooks-api
- collection_type: open
  name: Tableau REST API
  slug: open-tableau-desktop
common:
- group: commercial
  href: https://artifacts.apis.io/tableau-desktop/plans/tableau-desktop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tableau-desktop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tableau-desktop/rate-limits/tableau-desktop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tableau-desktop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tableau-desktop/finops/tableau-desktop-finops.yml
  title: ''
  type: FinOps
  url: finops/tableau-desktop-finops.yml
- group: company
  title: ''
  type: Website
  url: https://tableau.com
- group: other
  href: https://artifacts.apis.io/tableau-desktop/capabilities/tableau-desktop-capability-edges.yml
  title: Tableau Desktop Business Capability Map
  type: CapabilityMap
  url: capabilities/tableau-desktop-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tableau/extensions-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/tableau/extensions-api/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/tableau/extensions-api/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/tableau-desktop/agentic-access/tableau-desktop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tableau-desktop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tableau-desktop/security/tableau-desktop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tableau-desktop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tableau-desktop/authentication/tableau-desktop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tableau-desktop-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.tableau.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://www.tableau.com/developer/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tableau.com/developer/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.tableau.com/about/blog/developers
- group: operate
  title: ''
  type: Support
  url: https://www.tableau.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tableau.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tableau.com/privacy
- group: learn
  title: ''
  type: Training
  url: https://trailhead.salesforce.com/content/learn/modules/tableau-developer-platform/get-started-with-the-tableau-developer-platform
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tableau
created: '2024-01-01'
description: APIs and integration points for Tableau Desktop, a data visualization and business intelligence platform from Salesforce. Tableau provides REST APIs, embedding APIs, extension APIs, and SDK tools for building custom visualizations, automating server operations, and extending analytics capabilities.
features:
- description: Full CRUD operations on Tableau Server and Cloud resources including workbooks, data sources, and users.
  name: REST API Management
- description: Build custom interactive extensions that integrate third-party data and functionality into dashboards.
  name: Dashboard Extensions
- description: Create and manage .hyper data extract files with the Hyper API for optimized data loading.
  name: High-Performance Data Extracts
- description: Embed interactive Tableau visualizations in web applications with modern web components.
  name: Embedded Analytics
- description: Query content metadata and data lineage using GraphQL for governance and impact analysis.
  name: Metadata and Lineage
- description: Automate Tableau Server operations with the Python Server Client library.
  name: Python Automation
finops:
- has_sources: false
  method: generated
  name: Tableau Desktop Finops
  primary_unit: request
  service_category: API
  slug: tableau-desktop-finops
  template: true
graphqls:
- description: Discover and query metadata about Tableau content using GraphQL, including workbooks, data sources, flows, and lineage information.
  name: Tableau Desktop GraphQL API
  slug: tableau-desktop-graphql
image: /assets/icons/tableau-desktop.png
integrations:
- description: Native integration with Salesforce CRM for embedded analytics and data connectivity.
  name: Salesforce
- description: High-performance data connectivity with Snowflake cloud data warehouse.
  name: Snowflake
- description: Cloud deployment on AWS with S3, Redshift, and Athena data source support.
  name: AWS
- description: Azure integration with Synapse Analytics, Blob Storage, and Azure Active Directory.
  name: Azure
- description: TabPy server for executing Python scripts in Tableau calculated fields.
  name: Python
- description: Collaboration integration for sharing and subscribing to Tableau content in Slack.
  name: Slack
layout: provider
modified: '2026-09-16'
name: Tableau Desktop
nav: Providers
network: true
overview: 'Tableau Desktop is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Authentication API, Data Sources API, Projects API, and 9 more. Tagged areas include Analytics, Business Intelligence, Data Visualization, and Desktop Application.


  The Tableau Desktop catalog on APIs.io includes 1 Spectral governance ruleset.


  Tableau Desktop''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, training material, and 13 more developer resources.'
plans:
- name: Tableau Desktop Plans Pricing
  plan_count: 3
  slug: tableau-desktop-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Tableau Desktop Rate Limits
  slug: tableau-desktop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Tableau Desktop API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 4
  slug: tableau-desktop-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    - against: base
      contribution: -1.77
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 62.4
    developer_ergonomics: 55.8
    discoverability: 62.5
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tableau-desktop/tableau-desktop-2026-06-20T194845.png
security:
- kind: authentication
  name: Tableau Desktop Authentication
  slug: tableau-desktop-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tableau Desktop Domain Security
  slug: tableau-desktop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tableau-desktop
tags:
- Analytics
- Business Intelligence
- Data Visualization
- Desktop Application
use_cases:
- description: Embed interactive dashboards and visualizations into customer-facing web applications.
  name: Embedded Analytics
- description: Automate data extract creation and refresh workflows using the Hyper API and REST API.
  name: Data Pipeline Automation
- description: Migrate workbooks and data sources between Tableau Server environments programmatically.
  name: Content Migration
- description: Build write-back forms, custom controls, and third-party integrations as dashboard extensions.
  name: Custom Dashboard Extensions
- description: Track data lineage and content dependencies using the Metadata API for impact analysis.
  name: Data Governance
website: https://tableau.com
---
