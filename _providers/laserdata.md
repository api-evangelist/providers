---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-11-28'
api_count: 3
apis:
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: User account, sign-in, sessions, settings
  name: LaserData Account API
  slug: laserdata-account-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant API key management
  name: LaserData API Keys API
  slug: laserdata-api-keys-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant audit log + user activity
  name: LaserData Audit API
  slug: laserdata-audit-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  conformant_ops: 0
  description: Pricing, billing reports, invoices
  name: LaserData Billing API
  slug: laserdata-billing-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: BYOC cloud accounts
  name: LaserData Cloud Accounts API
  slug: laserdata-cloud-accounts-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Available clouds, regions, clusters, storages, tiers
  name: LaserData Clouds API
  slug: laserdata-clouds-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Deployment connectors
  name: LaserData Connectors API
  slug: laserdata-connectors-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Deployment lifecycle
  name: LaserData Deployments API
  slug: laserdata-deployments-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant divisions
  name: LaserData Divisions API
  slug: laserdata-divisions-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Environments within a division
  name: LaserData Environments API
  slug: laserdata-environments-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant invitations
  name: LaserData Invitations API
  slug: laserdata-invitations-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant members
  name: LaserData Members API
  slug: laserdata-members-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Notification channels (email, slack, webhook)
  name: LaserData Notification Channels API
  slug: laserdata-notification-channels-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Channel subscriptions to notification types
  name: LaserData Notification Subscriptions API
  slug: laserdata-notification-subscriptions-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Notifications listing
  name: LaserData Notifications API
  slug: laserdata-notifications-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Payment methods (Stripe)
  name: LaserData Payments API
  slug: laserdata-payments-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant roles and permissions
  name: LaserData Roles API
  slug: laserdata-roles-api
- baseURL: https://api.laserdata.cloud
  baseurl_source: declared
  description: Tenant CRUD, config, structure
  name: LaserData Tenants API
  slug: laserdata-tenants-api
artifact_total: 57
asyncapis:
- description: ''
  name: Laserdata Notifications Webhooks
  slug: laserdata-notifications-webhooks
collections:
- collection_type: open
  name: LaserData Cloud Audit Account API
  slug: open-laserdata-account-api
- collection_type: open
  name: LaserData Cloud Audit Account API Keys API
  slug: open-laserdata-api-keys-api
- collection_type: open
  name: LaserData Cloud Account Audit API
  slug: open-laserdata-audit-api
- collection_type: open
  name: LaserData Cloud Audit Account Billing API
  slug: open-laserdata-billing-api
- collection_type: open
  name: LaserData Cloud Audit Account Cloud Accounts API
  slug: open-laserdata-cloud-accounts-api
- collection_type: open
  name: LaserData Cloud Audit Account Clouds API
  slug: open-laserdata-clouds-api
- collection_type: open
  name: LaserData Cloud Audit Account Connectors API
  slug: open-laserdata-connectors-api
- collection_type: open
  name: LaserData Cloud Audit Account Deployments API
  slug: open-laserdata-deployments-api
- collection_type: open
  name: LaserData Cloud Audit Account Divisions API
  slug: open-laserdata-divisions-api
- collection_type: open
  name: LaserData Cloud Audit Account Environments API
  slug: open-laserdata-environments-api
- collection_type: open
  name: LaserData Cloud Audit Account Invitations API
  slug: open-laserdata-invitations-api
- collection_type: open
  name: LaserData Cloud Audit Account Members API
  slug: open-laserdata-members-api
- collection_type: open
  name: LaserData Cloud Audit Account Notification Channels API
  slug: open-laserdata-notification-channels-api
- collection_type: open
  name: LaserData Cloud Audit Account Notification Subscriptions API
  slug: open-laserdata-notification-subscriptions-api
- collection_type: open
  name: LaserData Cloud Audit Account Notifications API
  slug: open-laserdata-notifications-api
- collection_type: open
  name: LaserData Cloud Audit Account Payments API
  slug: open-laserdata-payments-api
- collection_type: open
  name: LaserData Cloud Audit Account Roles API
  slug: open-laserdata-roles-api
- collection_type: open
  name: LaserData Cloud Audit Account Tenants API
  slug: open-laserdata-tenants-api
common:
- group: commercial
  href: https://artifacts.apis.io/laserdata/plans/laserdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laserdata-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/laserdata/overview
- group: other
  href: https://artifacts.apis.io/laserdata/capabilities/laserdata-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/laserdata-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/laserdata/overlays/laserdata-audit-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/laserdata-audit-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://laserdata.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.laserdata.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://docs.laserdata.cloud
- group: docs
  title: ''
  type: APIReference
  url: https://api.laserdata.cloud/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.laserdata.cloud/getting-started/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://laserdata.cloud
- group: operate
  title: ''
  type: Support
  url: mailto:hey@laserdata.com
- group: company
  title: ''
  type: Blog
  url: https://laserdata.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laserdata
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laserdata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laserdata.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.laserdata.cloud
- group: agent
  href: https://artifacts.apis.io/laserdata/llms/laserdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laserdata-llms.txt
- group: build
  href: https://artifacts.apis.io/laserdata/packages/laserdata-packages.yml
  title: ''
  type: Packages
  url: packages/laserdata-packages.yml
- group: build
  href: https://artifacts.apis.io/laserdata/packages/laserdata-packages.yml
  title: ''
  type: SDKs
  url: packages/laserdata-packages.yml
- group: build
  href: https://artifacts.apis.io/laserdata/cli/laserdata-cli.yml
  title: ''
  type: CLI
  url: cli/laserdata-cli.yml
- group: auth
  href: https://artifacts.apis.io/laserdata/authentication/laserdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/laserdata-authentication.yml
- group: design
  href: https://artifacts.apis.io/laserdata/conventions/laserdata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/laserdata-conventions.yml
- group: design
  href: https://artifacts.apis.io/laserdata/conventions/laserdata-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/laserdata-conventions.yml
- group: design
  href: https://artifacts.apis.io/laserdata/errors/laserdata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/laserdata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/laserdata/lifecycle/laserdata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/laserdata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/laserdata/conformance/laserdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/laserdata-conformance.yml
- group: design
  href: https://artifacts.apis.io/laserdata/data-model/laserdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/laserdata-data-model.yml
- group: start
  href: https://artifacts.apis.io/laserdata/sandbox/laserdata-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/laserdata-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/laserdata/changelog/laserdata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/laserdata-changelog.yml
- group: design
  href: https://artifacts.apis.io/laserdata/asyncapi/laserdata-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/laserdata-notifications-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/laserdata/well-known/laserdata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/laserdata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/laserdata/mcp/laserdata-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/laserdata-mcp.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/laserdata/laser-sdk/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/laserdata/security/laserdata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/laserdata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/laserdata/security/laserdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laserdata-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/laserdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/laserdata/terms/laserdata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/laserdata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/laserdata/privacy/laserdata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/laserdata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/laserdata/eligibility/laserdata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/laserdata-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/laserdata/ai-preferences/laserdata-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/laserdata-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/laserdata/data-license/laserdata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/laserdata-data-license.yml
created: '2026-07-17'
description: LaserData is a hyper-efficient data streaming platform built in Rust for AI-native, real-time, and latency-sensitive workloads. Founded by the creators of Apache Iggy, LaserData packages the Iggy message-streaming engine — io_uring, thread-per-core, zero-copy deserialization, no garbage collection — as a managed cloud, BYOC, and on-premise product with sub-millisecond p99 latency and millions of messages per second per node. LaserData Cloud exposes a public REST control plane across three OpenAPI 3.1 services (Core, Audit, Notifier) covering tenants, divisions, environments, deployments, connectors, networking, API keys, roles and permissions, billing, notifications, and an immutable audit log, plus a per-deployment Supervisor API for configs, metrics, logs, diagnostic snapshots, and backups. The platform ships a first-party Rust SDK, a single-binary CLI with an interactive TUI, and an official Claude Code Agent Skill pack.
finops:
- has_sources: true
  method: derived
  name: LaserData Finops
  primary_unit: shared infrastructure deployment
  service_category: ''
  slug: laserdata-finops
  template: false
image: https://assets.laserdata.com/laserdata_dark.png
layout: provider
modified: '2026-07-19'
name: LaserData
nav: Providers
network: true
overview: 'LaserData publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, API Keys API, Audit API, and 15 more. Tagged areas include Streaming, Message Streaming, Event Streaming, Data Infrastructure, and Real-Time.


  The LaserData catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LaserData''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, CLI, and 34 more developer resources.'
plans:
- name: LaserData Plans Pricing
  plan_count: 5
  slug: laserdata-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: LaserData API Rules
  rule_count: 73
  severity_counts:
    error: 60
    hint: 0
    info: 4
    warn: 9
  slug: laserdata-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 66.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.86
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 71.9
    developer_ergonomics: 86.9
    discoverability: 78.6
    operational_transparency: 47.6
  previous_composite: 70.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/laserdata/laserdata-2026-07-25T224540.png
security:
- kind: authentication
  name: LaserData Authentication
  slug: laserdata-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: LaserData Domain Security
  slug: laserdata-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LaserData Vulnerability Disclosure
  slug: laserdata-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 14
skills:
- name: laser-access
  slug: laserdata-access
- name: laser-audit
  slug: laserdata-audit
- name: laser-backup
  slug: laserdata-backup
- name: laser-billing
  slug: laserdata-billing
- name: laser-channel
  slug: laserdata-channel
- name: laser-config
  slug: laserdata-config
- name: laser-context
  slug: laserdata-context
- name: laser-credentials
  slug: laserdata-credentials
- name: laser-debug
  slug: laserdata-debug
- name: laser-deploy
  slug: laserdata-deploy
- name: laser-iam
  slug: laserdata-iam
- name: laser-onboard
  slug: laserdata-onboard
- name: laser-snapshot
  slug: laserdata-snapshot
- name: laser-troubleshoot
  slug: laserdata-troubleshoot
slug: laserdata
tags:
- Streaming
- Message Streaming
- Event Streaming
- Data Infrastructure
- Real-Time
- Apache Iggy
- Rust
- Cloud Infrastructure
- AI Agents
- Observability
- Company
website: https://laserdata.com
---
