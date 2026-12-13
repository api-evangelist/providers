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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Atlassian Compass Agentic Access
  operation_count: 11
  slug: atlassian-compass-agentic-access
  summary_line: 11 operations · 9 acting
api_count: 2
apis:
- description: 'The Compass GraphQL API enables programmatic management of software components, scorecards, metrics, relationships, custom fields, and event ingestion within the Compass developer experience platform '
  name: Atlassian Compass GraphQL API
  slug: atlassian-compass-graphql-api
- baseURL: https://api.atlassian.com/graphql
  baseurl_source: declared
  description: Ingest events into a Compass event source
  name: Atlassian Compass Events API
  phrasing_intents:
  - id: createCompassEvent
    intent: Send an event into a Compass event source
    question: Can I push a deployment or build event into a Compass event source?
  phrasing_ops: 1
  slug: atlassian-compass-events-api
- baseURL: https://api.atlassian.com/graphql
  baseurl_source: declared
  description: Ingest metric values
  name: Atlassian Compass Metrics API
  phrasing_intents:
  - id: insertMetricValue
    intent: Send a metric value for a component
    question: Can I push a new metric value into a component's metric source in Compass?
  phrasing_ops: 1
  slug: atlassian-compass-metrics-api
- baseURL: https://api.atlassian.com/graphql
  baseurl_source: declared
  description: The attachment-rest-controller API from Atlassian Compass — 2 operation(s) for attachment-rest-controller.
  name: Atlassian Compass Attachment Rest Controller API
  phrasing_intents:
  - id: getAttachment
    intent: Download a Forge app file attached to a component
    question: How do I fetch a file my Forge app attached to a Compass component?
  - id: uploadAttachment
    intent: Attach a file to a component from a Forge app
    question: Can my Compass Forge app upload a file and attach it to a component?
  - id: deleteAttachment
    intent: Remove a Forge app attachment from a component
    question: How can I delete a file a Forge app attached to a component?
  - id: uploadAPISpec
    intent: Upload an API spec for a component
    question: Can I upload a swagger.yaml or OpenAPI file to a Compass component?
  - id: deleteAPISpec
    intent: Delete a component's API spec
    question: How do I remove the API specification from a Compass component?
  phrasing_ops: 5
  slug: atlassian-compass-attachment-rest-controller-api
- baseURL: https://api.atlassian.com/graphql
  baseurl_source: declared
  description: The entitlement-rest-controller API from Atlassian Compass — 1 operation(s) for entitlement-rest-controller.
  name: Atlassian Compass Entitlement Rest Controller API
  phrasing_intents:
  - id: evaluateEntitlements
    intent: Check a user's Compass entitlements on a site
    question: Which Compass entitlements does a given user have on our site?
  phrasing_ops: 1
  slug: atlassian-compass-entitlement-rest-controller-api
- baseURL: https://api.atlassian.com/graphql
  baseurl_source: declared
  description: The incoming-webhooks-rest-controller API from Atlassian Compass — 1 operation(s) for incoming-webhooks-rest-controller.
  name: Atlassian Compass Incoming Webhooks Rest Controller API
  phrasing_intents:
  - id: handleWebhookInvocation
    intent: Trigger an inbound Compass webhook
    question: Can a third-party tool call a Compass inbound webhook to create deployment events?
  phrasing_ops: 1
  slug: atlassian-compass-incoming-webhooks-rest-controller-api
- baseURL: https://api.atlassian.com/graphql
  baseurl_source: declared
  description: This resource represents package dependencies. Use this resource to associate package dependencies with a component.
  name: Atlassian Compass Package Dependencies API
  phrasing_intents:
  - id: uploadLockFile
    intent: Record a component's package dependencies from a lock file
    question: Can I load a package-lock.json into Compass to track a component's dependencies?
  - id: deleteLockFile
    intent: Delete package dependencies from one lock file source
    question: How do I remove all the package dependencies Compass recorded from one lock file?
  phrasing_ops: 2
  slug: atlassian-compass-package-dependencies-api
artifact_total: 46
asyncapis:
- description: ''
  name: Atlassian Compass Webhooks
  slug: atlassian-compass-webhooks
collections:
- collection_type: open
  name: Atlassian Compass REST Events API
  slug: open-atlassian-compass-events-api
- collection_type: open
  name: Atlassian Compass REST Events Metrics API
  slug: open-atlassian-compass-metrics-api
- collection_type: open
  name: Atlassian Compass REST API
  slug: open-atlassian-compass
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/atlassian-compass/overview
- group: docs
  href: https://artifacts.apis.io/atlassian-compass/openapi/atlassian-compass-compass-rest-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/atlassian-compass-compass-rest-api-openapi.json
- group: other
  href: https://artifacts.apis.io/atlassian-compass/overlays/atlassian-compass-compass-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/atlassian-compass-compass-rest-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/atlassian-compass/packages/atlassian-compass-packages.yml
  title: ''
  type: Packages
  url: packages/atlassian-compass-packages.yml
- group: build
  href: https://artifacts.apis.io/atlassian-compass/packages/atlassian-compass-packages.yml
  title: ''
  type: SDKs
  url: packages/atlassian-compass-packages.yml
- group: build
  href: https://artifacts.apis.io/atlassian-compass/cli/atlassian-compass-cli.yml
  title: ''
  type: CLI
  url: cli/atlassian-compass-cli.yml
- group: agent
  href: https://artifacts.apis.io/atlassian-compass/mcp/atlassian-compass-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/atlassian-compass-mcp.yml
- group: build
  href: https://artifacts.apis.io/atlassian-compass/mcp/atlassian-compass-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/atlassian-compass-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/atlassian-compass/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/atlassian-compass/llms/atlassian-compass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlassian-compass-llms.txt
- group: agent
  href: https://artifacts.apis.io/atlassian-compass/well-known/atlassian-compass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlassian-compass-well-known.yml
- group: auth
  href: https://artifacts.apis.io/atlassian-compass/well-known/atlassian-compass-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlassian-compass-security.txt
- group: auth
  href: https://artifacts.apis.io/atlassian-compass/security/atlassian-compass-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/atlassian-compass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atlassian-compass/security/atlassian-compass-trust-center.yml
  title: ''
  type: Compliance
  url: security/atlassian-compass-trust-center.yml
- group: design
  href: https://artifacts.apis.io/atlassian-compass/conformance/atlassian-compass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atlassian-compass-conformance.yml
- group: design
  href: https://artifacts.apis.io/atlassian-compass/conventions/atlassian-compass-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atlassian-compass-conventions.yml
- group: design
  href: https://artifacts.apis.io/atlassian-compass/errors/atlassian-compass-error-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atlassian-compass-error-types.yml
- group: design
  href: https://artifacts.apis.io/atlassian-compass/data-model/atlassian-compass-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atlassian-compass-data-model.yml
- group: design
  href: https://artifacts.apis.io/atlassian-compass/asyncapi/atlassian-compass-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/atlassian-compass-webhooks.yml
- group: design
  href: https://artifacts.apis.io/atlassian-compass/lifecycle/atlassian-compass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atlassian-compass-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/atlassian-compass/lifecycle/atlassian-compass-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/atlassian-compass-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/atlassian-compass/changelog/atlassian-compass-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/atlassian-compass-changelog.yml
- group: operate
  href: https://artifacts.apis.io/atlassian-compass/rate-limits/atlassian-compass-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atlassian-compass-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atlassian-compass/plans/atlassian-compass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atlassian-compass-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/atlassian-compass/finops/atlassian-compass-finops.yml
  title: ''
  type: FinOps
  url: finops/atlassian-compass-finops.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.atlassian.com/cloud/compass/rest/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.atlassian.com/roadmap/cloud
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/atlassian-labs/compass-examples
- group: agent
  href: https://artifacts.apis.io/atlassian-compass/agentic-access/atlassian-compass-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atlassian-compass-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/atlassian-compass/security/atlassian-compass-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atlassian-compass-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/atlassian-compass/security/atlassian-compass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atlassian-compass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atlassian-compass/security/atlassian-compass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlassian-compass-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/atlassian-compass/authentication/atlassian-compass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atlassian-compass-authentication.yml
- group: auth
  href: https://artifacts.apis.io/atlassian-compass/scopes/atlassian-compass-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/atlassian-compass-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.atlassian.com/software/compass
- group: start
  title: ''
  type: Portal
  url: https://developer.atlassian.com/cloud/compass/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.atlassian.com/cloud/compass/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.atlassian.com/cloud/compass/integrations/get-started-integrating-with-Compass/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.atlassian.com/cloud/compass/integrations/get-started-integrating-with-Compass/
- group: start
  title: ''
  type: Signup
  url: https://www.atlassian.com/software/compass
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atlassian
- group: operate
  title: ''
  type: StatusPage
  url: https://status.atlassian.com/
- group: operate
  title: ''
  type: Support
  url: https://support.atlassian.com/
- group: operate
  title: ''
  type: Community
  url: https://community.atlassian.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atlassian.com/legal/cloud-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlassian.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atlassian.com/software/compass/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.atlassian.com/blog/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.atlassian.com/cloud/compass/changelog/
- group: commercial
  href: https://artifacts.apis.io/atlassian-compass/terms/atlassian-compass-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlassian-compass-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlassian-compass/privacy/atlassian-compass-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlassian-compass-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlassian-compass/compliance/atlassian-compass-compliance.yml
  title: ''
  type: Attestations
  url: compliance/atlassian-compass-compliance.yml
- group: other
  href: https://artifacts.apis.io/atlassian-compass/eligibility/atlassian-compass-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlassian-compass-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/atlassian-compass/data-license/atlassian-compass-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlassian-compass-data-license.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/atlassian-labs/data-visualization-skill
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/atlassian-labs/dc-app-upgrade-skills
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/atlassian-labs/chippy
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/atlassian-labs/twg-plugins
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/atlassian-labs/agentic-development-starter-kit
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/atlassian-labs/atlassian-agent-plugins-beta
created: '2026-03-16'
description: Atlassian Compass is a developer experience platform that helps engineering teams understand, manage, and improve the health of their software components and services. It provides a centralized catalog of software components with scorecards, metrics, dependency tracking, and event ingestion to improve developer productivity and software quality. Compass exposes a GraphQL API for querying and mutating component data and a REST Operations API for integrations.
features:
- description: Central catalog of all software components with metadata, ownership, and lifecycle tracking across teams.
  name: Component Catalog
- description: Configurable scorecards that evaluate components against engineering standards and best practices to measure health.
  name: Scorecards
- description: Ingest build, deployment, incident, and vulnerability events from CI/CD pipelines and monitoring tools via webhooks and REST.
  name: Event Ingestion
- description: Track relationships and dependencies between software components to understand blast radius and system topology.
  name: Dependency Tracking
- description: Extend component metadata with custom text, number, boolean, and user fields to capture team-specific data.
  name: Custom Fields
- description: Build custom Compass apps using the Atlassian Forge platform with the GraphQL toolkit for deep platform integration.
  name: Forge Integration
finops:
- has_sources: true
  method: derived
  name: Atlassian Compass Finops
  primary_unit: user
  service_category: ''
  slug: atlassian-compass-finops
  template: false
graphqls:
- description: 'The Compass GraphQL API enables programmatic management of software components, scorecards, metrics, relationships, custom fields, and event ingestion within the Compass developer experience platform '
  name: Atlassian Compass GraphQL API
  slug: atlassian-compass-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atlassian-compass.png
integrations:
- description: Native integration with Jira for linking components to project tracking and incident management workflows.
  name: Jira
- description: Connect Bitbucket repositories to Compass components for automated code health and deployment event tracking.
  name: Bitbucket
- description: Integrate GitHub repositories and GitHub Actions CI/CD pipelines with Compass component events.
  name: GitHub
- description: Ingest PagerDuty incident events into Compass for on-call and incident tracking scorecard criteria.
  name: PagerDuty
- description: Connect Datadog monitoring data and deployment events to Compass component metrics.
  name: Datadog
- description: Manage Compass resources via the Atlassian Operations Terraform provider for infrastructure-as-code workflows.
  name: Terraform
layout: provider
mcp_servers:
- description: The official Atlassian Model Context Protocol server. It is a cloud-hosted bridge between an Atlassian Cloud site and an MCP client, and Atlassian's own README lists Compass among the supported produc
  name: Atlassian Rovo MCP Server
  slug: atlassian-rovo-mcp-server
modified: '2026-09-06'
name: Atlassian Compass
nav: Providers
network: true
overview: 'Atlassian Compass publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Events API, Metrics API, Attachment Rest Controller API, and 4 more. Tagged areas include Atlassian, Component Management, Developer Experience, Software Catalog, and GraphQL.


  The Atlassian Compass catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Atlassian Compass'' developer surface includes CLI, changelog, API reference, authentication, developer portal, documentation, getting-started guide, and 53 more developer resources.'
plans:
- name: Atlassian Compass Plans Pricing
  plan_count: 3
  slug: atlassian-compass-plans-pricing
- name: Atlassian Compass Price Estimates
  plan_count: 0
  slug: atlassian-compass-price-estimates
random_paper: 27
rate_limits:
- limit_count: 3
  name: Atlassian Compass Rate Limits
  slug: atlassian-compass-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Atlassian Compass API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 6
  slug: atlassian-compass-rules
scopes:
- name: Atlassian Compass Scopes
  scope_count: 4
  slug: atlassian-compass-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: exemplar
  composite: 77.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 73.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.16
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 62.8
    developer_ergonomics: 75.0
    discoverability: 75.0
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atlassian-compass/atlassian-compass-2026-06-20T172526.png
security:
- kind: authentication
  name: Atlassian Compass Authentication
  slug: atlassian-compass-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Atlassian Compass Domain Security
  slug: atlassian-compass-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Atlassian Compass Vulnerability Disclosure
  slug: atlassian-compass-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Atlassian Compass Trust Center
  slug: atlassian-compass-trust-center
  summary_line: FedRAMP
skill_count: 3
skills:
- name: atlassian-compass-attach-api-spec
  slug: atlassian-compass-attach-api-spec
- name: atlassian-compass-push-metric-value
  slug: atlassian-compass-push-metric-value
- name: atlassian-compass-send-deployment-event
  slug: atlassian-compass-send-deployment-event
slug: atlassian-compass
solutions:
- description: Provide engineering teams with a centralized platform to understand, manage, and improve the health of their software systems.
  name: Developer Experience Platform
- description: Enable platform engineering teams to enforce standards, track compliance, and improve developer productivity at scale.
  name: Platform Engineering
tags:
- Atlassian
- Component Management
- Developer Experience
- Software Catalog
- GraphQL
use_cases:
- description: Register and track all microservices, libraries, and software components with ownership and lifecycle metadata.
  name: Software Catalog Management
- description: Create scorecards to measure and improve engineering standards like on-call coverage, documentation, and security posture.
  name: Engineering Health Monitoring
- description: Ingest deployment and incident events to track DORA metrics including deployment frequency and change failure rate.
  name: DORA Metrics Tracking
- description: Map dependencies between services to identify coupling, blast radius, and architectural debt.
  name: Dependency Mapping
- description: Integrate Compass with internal developer portals and CI/CD pipelines for automated component registration and event tracking.
  name: Developer Portal Integration
website: https://www.atlassian.com/software/compass
---
