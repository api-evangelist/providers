---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 26.9
  scored_at: '2026-12-26'
api_count: 19
apis:
- description: Official Anomalo MCP (Model Context Protocol) server, published by Anomalo as a Google Gemini CLI extension under the Apache-2.0 license. Runs locally over stdio against a customer's own Anomalo insta
  name: Anomalo MCP Server
  slug: anomalo-mcp-server
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Access Groups API from Anomalo — 10 operation(s) for access groups.
  name: Anomalo Access Groups API
  slug: anomalo-access-groups-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The API Keys API from Anomalo — 2 operation(s) for api keys.
  name: Anomalo API Keys API
  slug: anomalo-api-keys-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Check Runs API from Anomalo — 2 operation(s) for check runs.
  name: Anomalo Check Runs API
  slug: anomalo-check-runs-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Checks API from Anomalo — 9 operation(s) for checks.
  name: Anomalo Checks API
  slug: anomalo-checks-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: Sets of unstructured documents Anomalo monitors and analyzes.
  name: Anomalo Document Collections API
  slug: anomalo-document-collections-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: Individual documents within a collection, and the issues found in them.
  name: Anomalo Documents API
  slug: anomalo-documents-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Exports API from Anomalo — 1 operation(s) for exports.
  name: Anomalo Exports API
  slug: anomalo-exports-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: Data quality issues detected across an organization's unstructured content.
  name: Anomalo Issues API
  slug: anomalo-issues-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Labels API from Anomalo — 5 operation(s) for labels.
  name: Anomalo Labels API
  slug: anomalo-labels-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Lineage API from Anomalo — 3 operation(s) for lineage.
  name: Anomalo Lineage API
  slug: anomalo-lineage-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Notification Channels API from Anomalo — 3 operation(s) for notification channels.
  name: Anomalo Notification Channels API
  slug: anomalo-notification-channels-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Organizations API from Anomalo — 3 operation(s) for organizations.
  name: Anomalo Organizations API
  slug: anomalo-organizations-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Sensitive Columns API from Anomalo — 2 operation(s) for sensitive columns.
  name: Anomalo Sensitive Columns API
  slug: anomalo-sensitive-columns-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The System API from Anomalo — 1 operation(s) for system.
  name: Anomalo System API
  slug: anomalo-system-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Tables API from Anomalo — 10 operation(s) for tables.
  name: Anomalo Tables API
  slug: anomalo-tables-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Tasks API from Anomalo — 1 operation(s) for tasks.
  name: Anomalo Tasks API
  slug: anomalo-tasks-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Users API from Anomalo — 6 operation(s) for users.
  name: Anomalo Users API
  slug: anomalo-users-api
- baseURL: https://app.anomalo.com/api/public/v1
  baseurl_source: declared
  description: The Warehouses API from Anomalo — 5 operation(s) for warehouses.
  name: Anomalo Warehouses API
  slug: anomalo-warehouses-api
artifact_total: 30
collections:
- collection_type: open
  name: Anomalo Public API
  slug: open-anomalo-public-api
- collection_type: open
  name: Anomalo Unstructured Data API
  slug: open-anomalo-unstructured
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.anomalo.com/feed/
- group: other
  href: https://artifacts.apis.io/anomalo/overlays/anomalo-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anomalo-public-api-overlay.yaml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/datagravity-ai/anomalo-gemini-extension/releases
- group: company
  title: ''
  type: Website
  url: https://www.anomalo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.anomalo.com/product-overview/
- group: operate
  title: ''
  type: Support
  url: https://www.anomalo.com/request-support/
- group: company
  title: ''
  type: Blog
  url: https://www.anomalo.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.anomalo.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anomalo-hq
- group: start
  title: ''
  type: SignUp
  url: https://www.anomalo.com/request-a-demo/
- group: start
  title: ''
  type: Login
  url: https://app.anomalo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anomalo.com/legal/subscription/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anomalo.com/legal/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.anomalo.com/legal/
- group: build
  title: ''
  type: Integrations
  url: https://www.anomalo.com/integrations/
- group: build
  href: https://artifacts.apis.io/anomalo/packages/anomalo-packages.yml
  title: ''
  type: Packages
  url: packages/anomalo-packages.yml
- group: build
  href: https://artifacts.apis.io/anomalo/packages/anomalo-packages.yml
  title: ''
  type: SDKs
  url: packages/anomalo-packages.yml
- group: build
  href: https://artifacts.apis.io/anomalo/cli/anomalo-cli.yml
  title: ''
  type: CLI
  url: cli/anomalo-cli.yml
- group: agent
  href: https://artifacts.apis.io/anomalo/mcp/anomalo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anomalo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anomalo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/anomalo/llms/anomalo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anomalo-llms.txt
- group: agent
  href: https://artifacts.apis.io/anomalo/well-known/anomalo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anomalo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/anomalo/authentication/anomalo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anomalo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anomalo/scopes/anomalo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anomalo-scopes.yml
- group: design
  href: https://artifacts.apis.io/anomalo/conventions/anomalo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anomalo-conventions.yml
- group: design
  href: https://artifacts.apis.io/anomalo/lifecycle/anomalo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anomalo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anomalo/conformance/anomalo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anomalo-conformance.yml
- group: design
  href: https://artifacts.apis.io/anomalo/errors/anomalo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anomalo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anomalo/data-model/anomalo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anomalo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/anomalo/changelog/anomalo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anomalo-changelog.yml
- group: auth
  href: https://artifacts.apis.io/anomalo/security/anomalo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anomalo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/anomalo/terms/anomalo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anomalo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anomalo/privacy/anomalo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anomalo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anomalo/eligibility/anomalo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anomalo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anomalo/ai-preferences/anomalo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anomalo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anomalo/data-license/anomalo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anomalo-data-license.yml
created: '2026-07-31'
description: Anomalo is an AI-powered data quality and data observability platform that automatically detects, alerts on, triages and helps resolve data issues before they reach analytics, reporting or AI models. It connects directly to cloud data warehouses and lakehouses — Snowflake, Databricks, BigQuery, Redshift, Amazon S3 and others — profiles the tables it monitors, and applies unsupervised machine learning to surface anomalies without requiring engineers to hand-author rules or maintain thresholds, alongside declaratively configured validation checks. The platform covers structured, semi-structured and unstructured data, performs root-cause analysis on failed checks, tracks table lineage, and routes alerts to Slack, Microsoft Teams, Jira, ServiceNow, PagerDuty and email. Anomalo exposes a REST Public API (`/api/public/v1/`) for warehouse connection, table configuration, check authoring and execution, check-run results, labels, lineage edges, users, API keys and access-group administration,
  plus a first-party Python client and CLI, an Apache Airflow provider, and an official MCP server shipped as a Google Gemini CLI extension. Anomalo is deployed per-tenant, with API documentation gated to customers; the company holds SOC 2 Type 2 and ISO 27001 attestations.
image: https://www.anomalo.com/wp-content/uploads/2024/01/logo-1.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 9 tools listed.
  name: Anomalo MCP Server
  slug: anomalo-mcp-server
modified: '2026-10-06'
name: Anomalo
nav: Providers
network: true
overview: 'Anomalo is listed with 19 APIs on the [APIs.io](https://apis.io/) network, including Access Groups API, API Keys API, Check Runs API, and 16 more. Tagged areas include Data Quality, Data Observability, Data Monitoring, Anomaly Detection, and Data Governance.


  The Anomalo catalog on APIs.io includes 1 Spectral governance ruleset.


  Anomalo''s developer surface includes documentation, support, engineering blog, signup flow, CLI, authentication, changelog, and 29 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Anomalo API Rules
  rule_count: 67
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 5
  slug: anomalo-rules
scopes:
- name: Anomalo Scopes
  scope_count: 3
  slug: anomalo-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 36.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.27
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 19.2
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 39.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 20
      marker_coverage: 100.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/anomalo/anomalo-2026-08-07T161419.png
security:
- kind: authentication
  name: Anomalo Authentication
  slug: anomalo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Anomalo Domain Security
  slug: anomalo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Check the data quality health of an Anomalo table
  slug: anomalo-check-table-health
  url: https://artifacts.apis.io/anomalo/skills/anomalo-check-table-health.md
- name: Summarize what is in an Anomalo-monitored table
  slug: anomalo-profile-table-data
  url: https://artifacts.apis.io/anomalo/skills/anomalo-profile-table-data.md
- name: Trigger an Anomalo check run and wait for the results
  slug: anomalo-run-checks-and-await-results
  url: https://artifacts.apis.io/anomalo/skills/anomalo-run-checks-and-await-results.md
- name: Triage a failed Anomalo check using table lineage
  slug: anomalo-triage-with-lineage
  url: https://artifacts.apis.io/anomalo/skills/anomalo-triage-with-lineage.md
slug: anomalo
tags:
- Data Quality
- Data Observability
- Data Monitoring
- Anomaly Detection
- Data Governance
- Data Lineage
- Data Profiling
- Data Validation
- Data Engineering
- Machine Learning
- Snowflake
- Databricks
- BigQuery
- Enterprise Data
- MCP
- Agent-Native
website: https://www.anomalo.com/
---
