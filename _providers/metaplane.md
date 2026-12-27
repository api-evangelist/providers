---
access_model:
  confidence: high
  label: Freemium · Self-serve signup · 14-day evaluation before choosing a plan
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Metaplane Agentic Access
  operation_count: 23
  slug: metaplane-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://dev.api.metaplane.dev
  baseurl_source: declared
  description: The Connections API from Metaplane — 4 operations for listing warehouse, BI and dbt connections, reading sync status, triggering a re-sync and rotating a connection private key.
  name: Metaplane Connections API
  phrasing_intents:
  - id: getAllConnections
    intent: List data warehouse connections
    question: Which data warehouse connections are configured in Metaplane?
  - id: getConnectionStatus
    intent: Check a connection's sync status
    question: Is my warehouse connection synced up to date?
  - id: syncConnection
    intent: Re-sync a connection
    question: How do I force a warehouse connection to re-sync?
  - id: updatePrivateKey
    intent: Rotate a connection's private key
    question: How do I rotate the private key on a warehouse connection?
  phrasing_ops: 4
  slug: metaplane-connections-api
- baseURL: https://dev.api.metaplane.dev
  baseurl_source: declared
  description: The Monitors API from Metaplane — 12 operations for creating, updating, running and reading data quality monitors, their evaluation history and their status, plus historic-data import and datapoint in
  name: Metaplane Monitors API
  phrasing_intents:
  - id: bulkGetTableMonitors
    intent: Get monitors on table paths
    question: Which monitors are set up on a batch of table paths?
  - id: createMonitor
    intent: Create a monitor on a table column
    question: How do I create a monitor on a column like sales_amount?
  - id: getAllMonitorsForSource
    intent: List monitors on a connection
    question: What monitors are configured on a given connection?
  - id: getEvaluationHistory
    intent: Get a monitor's evaluation history
    question: How has a monitor performed over time?
  - id: getMonitor
    intent: Get a monitor
    question: What are the settings of a specific monitor?
  - id: updateMonitor
    intent: Update a monitor
    question: How do I pause or rename an existing monitor?
  - id: getMonitors
    intent: Get monitors targeting a column
    question: Which monitors target a specific column?
  - id: getMonitorStatus
    intent: Get a monitor's status (deprecated)
    question: Is the deprecated status endpoint still available for a monitor?
  phrasing_ops: 12
  slug: metaplane-monitors-api
- baseURL: https://dev.api.metaplane.dev
  baseurl_source: declared
  description: 'The Tags API from Metaplane — 7 operations for bulk-labelling tables and monitors, removing tags, fetching tag definitions and reading tagged objects and monitors back. Tags are the routing dimension '
  name: Metaplane Tags API
  phrasing_intents:
  - id: fetchTagDefinitions
    intent: Look up tag definitions by name
    question: What does a given tag name mean in Metaplane?
  - id: fetchTaggedMonitors
    intent: List monitors tagged with a tag
    question: Which monitors carry a particular tag?
  - id: fetchTaggedObjects
    intent: List all objects tagged with a tag
    question: What tables and columns carry a given tag?
  - id: removeMonitorTags
    intent: Remove tags from a monitor
    question: How do I untag a monitor?
  - id: removeTableTags
    intent: Remove tags from a table
    question: How do I untag a table?
  - id: tagMonitors
    intent: Tag a batch of monitors
    question: How do I tag several monitors with one tag?
  - id: tagTables
    intent: Tag a batch of tables
    question: How do I tag tables by their absolute path?
  phrasing_ops: 7
  slug: metaplane-tags-api
artifact_total: 20
asyncapis:
- description: ''
  name: Metaplane Webhooks
  slug: metaplane-webhooks
collections:
- collection_type: open
  name: Metaplane Connections API
  slug: open-metaplane-connections-api
- collection_type: open
  name: Metaplane Connections Datapoints API
  slug: open-metaplane-datapoints-api
- collection_type: open
  name: Metaplane Connections Monitors API
  slug: open-metaplane-monitors-api
- collection_type: open
  name: Metaplane Connections Tags API
  slug: open-metaplane-tags-api
- collection_type: open
  name: Metaplane API
  slug: open-metaplane
common:
- group: other
  href: https://artifacts.apis.io/metaplane/capabilities/metaplane-capability-edges.yml
  title: Metaplane Business Capability Map
  type: CapabilityMap
  url: capabilities/metaplane-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.metaplane.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metaplane.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.metaplane.dev/reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.metaplane.dev/docs/setting-up-metaplane-for-the-first-time
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metaplane.dev/pricing
- group: commercial
  href: https://artifacts.apis.io/metaplane/plans/metaplane-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metaplane-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metaplane/rate-limits/metaplane-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metaplane-rate-limits.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.metaplane.dev/signup
- group: start
  title: ''
  type: Login
  url: https://www.metaplane.dev/login
- group: operate
  title: ''
  type: Support
  url: https://www.metaplane.dev/book-a-demo
- group: company
  title: ''
  type: Blog
  url: https://www.metaplane.dev/blog/rss.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.metaplane.dev/changelog
- group: operate
  href: https://artifacts.apis.io/metaplane/changelog/metaplane-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/metaplane-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.metaplane.dev
- group: design
  href: https://artifacts.apis.io/metaplane/lifecycle/metaplane-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/metaplane-lifecycle.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metaplane.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metaplane.dev/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/metaplane
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/metaplane
- group: build
  title: ''
  type: Integrations
  url: https://www.metaplane.dev/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.metaplane.dev/llms.txt
- group: agent
  href: https://artifacts.apis.io/metaplane/llms/metaplane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metaplane-llms.txt
- group: build
  href: https://artifacts.apis.io/metaplane/cli/metaplane-cli.yml
  title: ''
  type: CLI
  url: cli/metaplane-cli.yml
- group: build
  href: https://artifacts.apis.io/metaplane/packages/metaplane-packages.yml
  title: ''
  type: Packages
  url: packages/metaplane-packages.yml
- group: auth
  href: https://artifacts.apis.io/metaplane/authentication/metaplane-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metaplane-authentication.yml
- group: design
  href: https://artifacts.apis.io/metaplane/conventions/metaplane-conventions.yml
  title: ''
  type: Conventions
  url: conventions/metaplane-conventions.yml
- group: design
  href: https://artifacts.apis.io/metaplane/data-model/metaplane-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metaplane-data-model.yml
- group: design
  href: https://artifacts.apis.io/metaplane/errors/metaplane-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metaplane-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metaplane/conformance/metaplane-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metaplane-conformance.yml
- group: auth
  href: https://artifacts.apis.io/metaplane/security/metaplane-trust-center.yml
  title: ''
  type: Compliance
  url: security/metaplane-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/metaplane/security/metaplane-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metaplane-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/metaplane/security/metaplane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metaplane-domain-security.yml
- group: design
  href: https://artifacts.apis.io/metaplane/asyncapi/metaplane-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/metaplane-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/metaplane/mcp/metaplane-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/metaplane-mcp.yml
- group: agent
  href: https://artifacts.apis.io/metaplane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/metaplane/agentic-access/metaplane-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metaplane-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/metaplane/finops/metaplane-finops.yml
  title: ''
  type: FinOps
  url: finops/metaplane-finops.yml
- group: commercial
  href: https://artifacts.apis.io/metaplane/terms/metaplane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metaplane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metaplane/privacy/metaplane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metaplane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metaplane/compliance/metaplane-compliance.yml
  title: ''
  type: Attestations
  url: compliance/metaplane-compliance.yml
created: '2026-03-27'
description: Metaplane is a data observability platform for data teams — automated anomaly detection, data quality monitoring, column-level lineage, schema-change alerting and data CI/CD across Snowflake, BigQuery, Redshift, Databricks, ClickHouse, Postgres, MySQL, SQL Server, S3, dbt, Airflow and the major BI tools. Metaplane learns the normal behaviour of every monitored table with an ML model and raises grouped incidents when volume, freshness, nullness, uniqueness, cardinality or a custom SQL metric drifts out of bounds. It exposes a REST API of 23 operations over connections, monitors, monitor evaluations, datapoint ingestion and tags, documented on a ReadMe developer portal, plus outbound incident webhooks and a free local CLI for visualising dbt runs. Metaplane was acquired by Datadog in April 2025 and continues to operate as a standalone product surface.
finops:
- has_sources: true
  method: derived
  name: Metaplane Finops
  primary_unit: ''
  service_category: ''
  slug: metaplane-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metaplane.png
layout: provider
modified: '2026-08-29'
name: Metaplane
nav: Providers
network: true
overview: 'Metaplane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Connections API, Monitors API, and Tags API. Tagged areas include AIOps, Data Observability, Data Quality, Anomaly Detection, and Data Lineage.


  The Metaplane catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Metaplane''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, engineering blog, and 34 more developer resources.'
plans:
- name: Metaplane Plans Pricing
  plan_count: 3
  slug: metaplane-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Metaplane Rate Limits
  slug: metaplane-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Metaplane API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: metaplane-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.66
  coverage:
    artifact_dirs: 38
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metaplane/metaplane-2026-06-20T185251.png
security:
- kind: authentication
  name: Metaplane Authentication
  slug: metaplane-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Metaplane Domain Security
  slug: metaplane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Metaplane Trust Center
  slug: metaplane-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: metaplane-create-and-verify-a-monitor
  slug: metaplane-create-and-verify-a-monitor
  url: https://artifacts.apis.io/metaplane/skills/metaplane-create-and-verify-a-monitor.md
- name: metaplane-onboard-a-warehouse-connection
  slug: metaplane-onboard-a-warehouse-connection
  url: https://artifacts.apis.io/metaplane/skills/metaplane-onboard-a-warehouse-connection.md
- name: metaplane-tag-and-triage-data-assets
  slug: metaplane-tag-and-triage-data-assets
  url: https://artifacts.apis.io/metaplane/skills/metaplane-tag-and-triage-data-assets.md
slug: metaplane
tags:
- AIOps
- Data Observability
- Data Quality
- Anomaly Detection
- Data Lineage
- Monitoring
- Analytics
- Data Engineering
- dbt
- Snowflake
website: https://www.metaplane.dev
---
