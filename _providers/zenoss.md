---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - '{''url'': ''https://www.zenoss.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.virtana.com/service-observability/ — a different registrable domain (zenoss.com -> virtana.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Versioned /v1 REST API for the Zenoss (Virtana Service Observability) platform. Covers the data receiver (metrics, events, entity models), event query and event management, model context (entity searc
  name: Virtana Service Observability API
  slug: zenoss
- description: First-party proto3 service contracts published at github.com/zenoss/zenoss-protobufs and released as a Go module (v1.5.5, 2026-07-27). DataReceiverService carries unary PutEvents, PutMetrics and PutMo
  name: Zenoss Cloud gRPC Services
  slug: zenoss-grpc
- description: The long-standing Zenoss JSON router API, still documented and supported for Zenoss Cloud Collection Zones and on-premises Zenoss Resource Manager / Service Dynamics. Every call is an HTTP POST of a J
  name: Zenoss API for Collection Zone and Resource Manager
  slug: zenoss-router-api
artifact_total: 14
asyncapis:
- description: ''
  name: Zenoss Webhooks
  slug: zenoss-webhooks
common:
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/zenoss/zenoss-protobufs/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.zenoss.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zenoss.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zenoss.io/api/zenoss-api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zenoss.io/start/get-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenoss
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zenoss-inc-
- group: company
  title: ''
  type: Blog
  url: https://www.virtana.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.virtana.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.virtana.com/support/
- group: start
  title: ''
  type: Login
  url: https://app.cloud.virtana.com/ui/new-signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtana.com/legal-notices/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtana.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zenoss.io/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.zenoss.io/admin/updates/deprecation.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.zenoss.io/admin/updates/cloud-updates.html
- group: operate
  href: https://artifacts.apis.io/zenoss/changelog/zenoss-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zenoss-changelog.yml
- group: design
  href: https://artifacts.apis.io/zenoss/lifecycle/zenoss-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zenoss-lifecycle.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://docs.zenoss.io/glossary/glossary.html
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.virtana.com/trust/
- group: auth
  href: https://artifacts.apis.io/zenoss/security/zenoss-trust-center.yml
  title: ''
  type: Compliance
  url: security/zenoss-trust-center.yml
- group: design
  href: https://artifacts.apis.io/zenoss/conformance/zenoss-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenoss-conformance.yml
- group: build
  href: https://artifacts.apis.io/zenoss/packages/zenoss-packages.yml
  title: ''
  type: Packages
  url: packages/zenoss-packages.yml
- group: build
  href: https://artifacts.apis.io/zenoss/packages/zenoss-packages.yml
  title: ''
  type: SDKs
  url: packages/zenoss-packages.yml
- group: auth
  href: https://artifacts.apis.io/zenoss/authentication/zenoss-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenoss-authentication.yml
- group: design
  href: https://artifacts.apis.io/zenoss/conventions/zenoss-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenoss-conventions.yml
- group: design
  href: https://artifacts.apis.io/zenoss/errors/zenoss-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zenoss-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zenoss/data-model/zenoss-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zenoss-data-model.yml
- group: design
  href: https://artifacts.apis.io/zenoss/asyncapi/zenoss-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zenoss-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/zenoss/plans/zenoss-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenoss-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zenoss/rate-limits/zenoss-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zenoss-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zenoss/finops/zenoss-finops.yml
  title: ''
  type: FinOps
  url: finops/zenoss-finops.yml
- group: auth
  href: https://artifacts.apis.io/zenoss/security/zenoss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenoss-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zenoss/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zenoss/llms/zenoss-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenoss-llms.txt
- group: operate
  href: https://artifacts.apis.io/zenoss/deprecation/zenoss-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/zenoss-deprecation-policy.yml
created: '2026-03-27'
description: Zenoss is an AIOps and full-stack IT infrastructure monitoring platform, acquired by Virtana in May 2025 and now sold as Virtana Service Observability. It ingests metrics, events and entity models from hybrid estates — VMware, Nutanix, Kubernetes, AWS, Azure, GCP, network and storage — through on-premises Collection Zones, streaming agents and OpenTelemetry/OTLP, then applies dependency mapping, event correlation and anomaly detection to turn raw signal into service impact. The developer surface is a versioned /v1 REST API covering data ingest, event query and management, entity/model context, maintenance windows, the metric dictionary, notification Actions, credentials and user management, plus first-party proto3/gRPC contracts for the data receiver and data registry. API clients authenticate with a long-lived key in the zenoss-api-key header, issued per API Client from the console, and each tenant is assigned one of four regional endpoints.
finops:
- has_sources: true
  method: derived
  name: Zenoss Finops
  primary_unit: ''
  service_category: ''
  slug: zenoss-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenoss.png
layout: provider
modified: '2026-08-29'
name: Zenoss
nav: Providers
network: true
overview: 'Zenoss is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AIOps, Monitoring, Observability, Infrastructure, and Hybrid Cloud.


  The Zenoss catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Zenoss'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 29 more developer resources.'
plans:
- name: Zenoss Plans Pricing
  plan_count: 0
  slug: zenoss-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Zenoss Rate Limits
  slug: zenoss-rate-limits
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 47.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.75
  coverage:
    artifact_dirs: 27
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 39.0
    developer_ergonomics: 55.2
    discoverability: 78.6
    operational_transparency: 52.4
  previous_composite: 48.8
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenoss/zenoss-2026-06-20T201817.png
security:
- kind: authentication
  name: Zenoss Authentication
  slug: zenoss-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Zenoss Domain Security
  slug: zenoss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zenoss Trust Center
  slug: zenoss-trust-center
  summary_line: SOC 2 Type II, CSA STAR Registry
skill_count: 4
skills:
- name: zenoss-ingest-telemetry
  slug: zenoss-ingest-telemetry
  url: https://artifacts.apis.io/zenoss/skills/zenoss-ingest-telemetry.md
- name: zenoss-maintenance-windows
  slug: zenoss-maintenance-windows
  url: https://artifacts.apis.io/zenoss/skills/zenoss-maintenance-windows.md
- name: zenoss-notification-actions
  slug: zenoss-notification-actions
  url: https://artifacts.apis.io/zenoss/skills/zenoss-notification-actions.md
- name: zenoss-triage-events
  slug: zenoss-triage-events
  url: https://artifacts.apis.io/zenoss/skills/zenoss-triage-events.md
slug: zenoss
tags:
- AIOps
- Monitoring
- Observability
- Infrastructure
- Hybrid Cloud
- OpenTelemetry
- gRPC
- Metrics
website: https://www.zenoss.com
---
