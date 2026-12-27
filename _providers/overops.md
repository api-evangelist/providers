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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 1
  name: Overops Agentic Access
  operation_count: 144
  slug: overops-agentic-access
  summary_line: 144 operations · 68 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate alerting rules for detecting and disseminating anomalies such as introduction of new events and regressions to different communication channels (e.g. Email, Jira, Slack, Uder defi
  name: Overops Alerts API
  slug: overops-alerts-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate grouping of views into logical categories (e.g "CI/CD", "Favorites")
  name: Overops Categories API
  slug: overops-categories-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate code filters to include / exclude 3rd party and utility classes from OverOps analysis and data capture.
  name: Overops Code Redaction API
  slug: overops-code-redaction-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate data redaction of PII with target environments.
  name: Overops Data Redaction API
  slug: overops-data-redaction-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: The Entry Points API from Overops — 11 operation(s) for entry points.
  name: Overops Entry Points API
  slug: overops-entry-points-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch monitoring status and control OverOps Agents and Collectors
  name: Overops Environment Management API
  slug: overops-environment-management-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate OverOps Automated Root Cause Events and Snapshots
  name: Overops Events API
  slug: overops-events-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch general information about provisioned OverOps enviroments
  name: Overops General API
  slug: overops-general-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate events labels
  name: Overops Labels API
  slug: overops-labels-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate dynamic data exported to StatsD, which enables using a variety of third-party tools, providing control over application data from OverOps.
  name: Overops Publish Metrics API
  slug: overops-publish-metrics-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch system metrics
  name: Overops System Metrics API
  slug: overops-system-metrics-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: APIs related to team management of a service
  name: Overops Team Management API
  slug: overops-team-management-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate OverOps Timers - bottleneck detection and performance diagnosis
  name: Overops Timers API
  slug: overops-timers-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate User Defined Functinos - OverOps extensions using Lambdas.
  name: Overops UDFs API
  slug: overops-udfs-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch volumetric time series data about observed code events within OverOps monitored applications filtered by server cluster, application and deployments.
  name: Overops View Metrics API
  slug: overops-view-metrics-api
- baseURL: https://api.overops.com/api/v1
  baseurl_source: declared
  description: Fetch and manipulate grouping of events (i.e. Views) according to attribute sets (e.g. "uncaught exceptions", "errors from package com.acme")
  name: Overops Views API
  slug: overops-views-api
artifact_total: 38
collections:
- collection_type: open
  name: Services Alerts API
  slug: open-overops-alerts-api
- collection_type: open
  name: Services Alerts Categories API
  slug: open-overops-categories-api
- collection_type: open
  name: Services Alerts Code Redaction API
  slug: open-overops-code-redaction-api
- collection_type: open
  name: Services Alerts Data Redaction API
  slug: open-overops-data-redaction-api
- collection_type: open
  name: Services Alerts Entry Points API
  slug: open-overops-entry-points-api
- collection_type: open
  name: Services Alerts Environment Management API
  slug: open-overops-environment-management-api
- collection_type: open
  name: Services Alerts Events API
  slug: open-overops-events-api
- collection_type: open
  name: Services Alerts General API
  slug: open-overops-general-api
- collection_type: open
  name: Services Alerts Labels API
  slug: open-overops-labels-api
- collection_type: open
  name: Services Alerts Publish Metrics API
  slug: open-overops-publish-metrics-api
- collection_type: open
  name: Services Alerts System Metrics API
  slug: open-overops-system-metrics-api
- collection_type: open
  name: Services Alerts Team Management API
  slug: open-overops-team-management-api
- collection_type: open
  name: Services Alerts Timers API
  slug: open-overops-timers-api
- collection_type: open
  name: Services Alerts UDFs API
  slug: open-overops-udfs-api
- collection_type: open
  name: Services Alerts View Metrics API
  slug: open-overops-view-metrics-api
- collection_type: open
  name: Services Alerts Views API
  slug: open-overops-views-api
common:
- group: other
  href: https://artifacts.apis.io/overops/capabilities/overops-capability-edges.yml
  title: Overops Business Capability Map
  type: CapabilityMap
  url: capabilities/overops-capability-edges.yml
- group: other
  title: Harness
  type: ParentCompany
  url: https://apis.io/providers/harness/
- group: company
  title: ''
  type: Website
  url: https://overops.com
- group: other
  href: https://artifacts.apis.io/overops/overlays/overops-services-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/overops-services-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/overops/agentic-access/overops-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/overops-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/overops/security/overops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overops-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/overops/authentication/overops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overops-authentication.yml
- group: build
  href: https://artifacts.apis.io/overops/packages/overops-packages.yml
  title: ''
  type: Packages
  url: packages/overops-packages.yml
- group: build
  href: https://artifacts.apis.io/overops/packages/overops-packages.yml
  title: ''
  type: SDKs
  url: packages/overops-packages.yml
- group: agent
  href: https://artifacts.apis.io/overops/well-known/overops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overops-well-known.yml
- group: agent
  href: https://artifacts.apis.io/overops/mcp/overops-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/overops-mcp.yml
- group: agent
  href: https://artifacts.apis.io/overops/llms/overops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overops-llms.txt
- group: design
  href: https://artifacts.apis.io/overops/conformance/overops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overops-conformance.yml
- group: design
  href: https://artifacts.apis.io/overops/errors/overops-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overops-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overops/lifecycle/overops-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/overops-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/overops/conventions/overops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overops-conventions.yml
- group: operate
  href: https://artifacts.apis.io/overops/changelog/overops-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/overops-changelog.yml
- group: design
  href: https://artifacts.apis.io/overops/data-model/overops-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overops-data-model.yml
- group: agent
  href: https://artifacts.apis.io/overops/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.overops.com
- group: docs
  title: ''
  type: Documentation
  url: https://doc.overops.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://doc.overops.com/reference
- group: operate
  title: What's New
  type: ChangeLog
  url: https://doc.overops.com/docs/whats-new
- group: operate
  title: ''
  type: Support
  url: https://support.overops.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/overops
- group: start
  title: ''
  type: Login
  url: https://app.overops.com
created: '2026-07-17'
description: OverOps (formerly Takipi) is a continuous reliability platform that helps teams who ship software ensure rapid code changes do not degrade the customer experience. It runs in the cloud or on-premises, instruments Java and .NET applications with a micro-agent, and automatically identifies, prevents, and resolves critical software issues across CI/CD, testing, and production. OverOps captures true root-cause code snapshots (stack, source, and variable state) at the moment of failure and exposes everything through a REST API that lets admins and users automate every action available in the OverOps UI. OverOps was acquired by Harness; overops.com now redirects to harness.io, while the developer API, documentation, and application hosts remain live.
image: https://files.readme.io/dd13086-small-Logo_white.png
layout: provider
modified: '2026-09-16'
name: Overops
nav: Providers
network: true
overview: 'Overops publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Alerts API, Categories API, Code Redaction API, and 13 more. Tagged areas include Company, Observability, Reliability, Error Monitoring, and Application Performance.


  The Overops catalog on APIs.io includes 1 Spectral governance ruleset.


  Overops'' developer surface includes authentication, changelog, documentation, API reference, support, and 21 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Overops API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 12
  slug: overops-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.09
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 51.7
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/overops/overops-2026-08-07T191135.png
security:
- kind: authentication
  name: Overops Authentication
  slug: overops-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Overops Domain Security
  slug: overops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Configure OverOps view alerting
  slug: overops-configure-view-alerting
  url: https://artifacts.apis.io/overops/skills/overops-configure-view-alerting.md
- name: Triage production errors with OverOps
  slug: overops-triage-production-errors
  url: https://artifacts.apis.io/overops/skills/overops-triage-production-errors.md
slug: overops
tags:
- Company
- Observability
- Reliability
- Error Monitoring
- Application Performance
- Java
- DevOps
- Code Quality
website: https://overops.com
---
