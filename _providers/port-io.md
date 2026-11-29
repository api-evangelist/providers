---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 80
  human_in_the_loop: 0
  name: Port Agentic Access
  operation_count: 128
  slug: port-io-agentic-access
  summary_line: 128 operations · 80 acting
api_count: 2
apis:
- description: Public REST API for the Port platform. Bearer-token authenticated (3-hour tokens minted from Port credentials), with regional base URLs for EU and US tenants. Body size capped at 1 MiB and every respo
  name: Port REST API
  slug: rest-api
- description: Endpoints to create, read, update, and delete blueprints - the schemas that define an organization's data model in the Port catalog (services, environments, AI agents, cloud resources, etc.).
  name: Port Blueprints API
  slug: blueprints
- description: Endpoints to create, search, update, and delete entities (instances of a blueprint) in the Port catalog, plus bulk operations and relations.
  name: Port Entities API
  slug: entities
- description: Endpoints to manage self-service actions on blueprints and entities - day-2 operations, scaffolding, and workflows that developers run from the Port UI or programmatically.
  name: Port Actions API
  slug: actions
- description: Endpoints to trigger action runs, fetch their status and logs, post progress updates from external runners, and approve or reject pending runs.
  name: Port Action Runs API
  slug: action-runs
- description: Endpoints to define and orchestrate multi-step workflows that chain Port actions, integration runs, and approvals.
  name: Port Workflows API
  slug: workflows
- description: Endpoints to manage scorecards (production readiness, security, SLO compliance, etc.) and query scores per entity.
  name: Port Scorecards API
  slug: scorecards
- description: Endpoints to register, configure, and ingest data from Port integrations (Ocean), including resync, mapping configuration, and integration lifecycle.
  name: Port Integrations API
  slug: integrations
- description: Endpoints to register webhook subscriptions and to receive inbound webhook events from upstream systems for ingestion into the Port catalog.
  name: Port Webhooks API
  slug: webhooks
- description: Endpoints to manage teams, users, roles, and team-membership for the Port organization.
  name: Port Teams and Users API
  slug: teams-users
- description: Endpoints to query Port audit logs for catalog, action, integration, and administrative events.
  name: Port Audit API
  slug: audit
- description: Endpoints to manage AI agents, prompts, memory, and LLM-driven capabilities embedded in the Port platform.
  name: Port AI and LLM Management API
  slug: ai-agents
- description: Endpoints to manage portal pages, apps, and plugin extensions that compose the developer-facing surface of the Port IDP.
  name: Port Pages, Apps, and Plugins API
  slug: pages
- description: Open-source framework used to build Port integrations that ingest data from third-party systems into the catalog. Maintained at github.com/port-labs/ocean.
  name: Port Ocean Integration Framework
  slug: ocean
- baseURL: https://api.port.io
  baseurl_source: declared
  description: Manage blueprint definitions in the software catalog.
  name: Port Blueprints API
  slug: port-io-blueprints-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: Manage catalog entities created from blueprints.
  name: Port Entities API
  slug: port-io-entities-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Action Runs API from Port — 6 operation(s) for action runs.
  name: Port Action Runs API
  slug: port-io-action-runs-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Actions API from Port — 5 operation(s) for actions.
  name: Port Actions API
  slug: port-io-actions-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The AI API from Port — 1 operation(s) for ai.
  name: Port AI API
  slug: port-io-ai-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Apps API from Port — 3 operation(s) for apps.
  name: Port Apps API
  slug: port-io-apps-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Audit API from Port — 1 operation(s) for audit.
  name: Port Audit API
  slug: port-io-audit-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Authentication / Authorization API from Port — 2 operation(s) for authentication / authorization.
  name: Port Authentication / Authorization API
  slug: port-io-authentication-authorization-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Folders API from Port — 2 operation(s) for folders.
  name: Port Folders API
  slug: port-io-folders-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Integrations API from Port — 4 operation(s) for integrations.
  name: Port Integrations API
  slug: port-io-integrations-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Migrations API from Port — 3 operation(s) for migrations.
  name: Port Migrations API
  slug: port-io-migrations-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Organization API from Port — 3 operation(s) for organization.
  name: Port Organization API
  slug: port-io-organization-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Pages API from Port — 8 operation(s) for pages.
  name: Port Pages API
  slug: port-io-pages-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Scorecard Groups API from Port — 3 operation(s) for scorecard groups.
  name: Port Scorecard Groups API
  slug: port-io-scorecard-groups-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Scorecards API from Port — 3 operation(s) for scorecards.
  name: Port Scorecards API
  slug: port-io-scorecards-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Teams API from Port — 2 operation(s) for teams.
  name: Port Teams API
  slug: port-io-teams-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Users API from Port — 5 operation(s) for users.
  name: Port Users API
  slug: port-io-users-api
- baseURL: https://api.port.io
  baseurl_source: declared
  description: The Webhook API from Port — 3 operation(s) for webhook.
  name: Port Webhook API
  slug: port-io-webhook-api
artifact_total: 44
collections:
- collection_type: open
  name: Port REST Blueprints API
  slug: open-port-io-blueprints-api
- collection_type: open
  name: Port REST Blueprints Entities API
  slug: open-port-io-entities-api
- collection_type: open
  name: Port REST API
  slug: open-port-io
common:
- group: other
  href: https://artifacts.apis.io/port-io/capabilities/port-io-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/port-io-capability-edges.yml
- group: docs
  title: ''
  type: OpenAPISource
  url: https://api.port.io/swagger/json
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/port-labs/ocean/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/port-labs/ocean/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/port-labs/ocean/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/port-labs/ocean/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/port-labs/ocean/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/port-io/agentic-access/port-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/port-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/port-io/security/port-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/port-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/port-io/security/port-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/port-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/port-io/security/port-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/port-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/port-io/authentication/port-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/port-io-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getport
- group: company
  title: ''
  type: Website
  url: https://www.port.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.port.io/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/port-labs
- group: commercial
  href: https://artifacts.apis.io/port-io/plans/port-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/port-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/port-io/rate-limits/port-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/port-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/port-io/finops/port-io-finops.yml
  title: ''
  type: FinOps
  url: finops/port-io-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.port.io/llms.txt
- group: other
  href: https://artifacts.apis.io/port-io/compliance/port-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/port-io-compliance.yml
created: '2026-05-23'
description: Port is an Internal Developer Portal built around an API-first software catalog, customizable blueprints and entities, self-service actions, and scorecards. Platform teams model their own domain (services, environments, pipelines, AI agents, cloud resources) as blueprints, ingest data from integrations (GitHub, GitLab, AWS, Azure, GCP, Kubernetes, Datadog, PagerDuty, Snyk, ServiceNow), and expose developer workflows as self-service actions backed by GitHub Actions, GitLab pipelines, Jenkins, Argo, or webhooks. Everything in Port - blueprints, entities, actions, runs, scorecards, integrations, pages, webhooks, AI agents - is reachable via the public REST API.
finops:
- has_sources: false
  method: generated
  name: Port Finops
  primary_unit: ''
  service_category: API
  slug: port-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/port-io.png
layout: provider
modified: '2026-05-23'
name: Port
nav: Providers
network: true
overview: 'Port publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Blueprints API, Entities API, Action Runs API, and 29 more. Tagged areas include Internal Developer Portal, Service Catalog, Self-Service Actions, Platform Engineering, and Scorecards.


  The Port catalog on APIs.io includes 1 Spectral governance ruleset.


  Port''s developer surface includes authentication, documentation, GitHub presence, and 18 more developer resources.'
plans:
- name: Port Plans Pricing
  plan_count: 1
  slug: port-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Port Rate Limits
  slug: port-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Port API Rules
  rule_count: 56
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 15
  slug: port-io-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: base
      contribution: 5.25
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 32.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.19
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 21.4
    discoverability: 73.2
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 85.0
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 18
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/port-io/port-io-2026-06-20T191928.png
security:
- kind: authentication
  name: Port Authentication
  slug: port-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Port Domain Security
  slug: port-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Port Vulnerability Disclosure
  slug: port-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Port Trust Center
  slug: port-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: port-io
tags:
- Internal Developer Portal
- Service Catalog
- Self-Service Actions
- Platform Engineering
- Scorecards
- Developer Experience
- Developer Portal
website: https://www.port.io/
---
