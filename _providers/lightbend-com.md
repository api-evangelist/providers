---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 50
  name: Lightbend Agentic Access
  operation_count: 70
  slug: lightbend-com-agentic-access
  summary_line: 70 operations · 50 acting · 50 human-in-the-loop
api_count: 2
apis:
- description: gRPC API of the Akka Platform API for managing organizations, projects, billing, users and authentication, served at api.kalix.io:443 over TLS. Akka publishes the protobuf schemas in the akka/platform
  name: Akka Federation Plane API
  slug: akka-federation-plane-api
- baseURL: https://api.gcp-us-east1.akka.io
  baseurl_source: declared
  description: The AkkaControlPlane API from Lightbend, for akkacontrolplane.
  name: Lightbend Akka Control Plane API
  slug: lightbend-com-akkacontrolplane-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/lightbend-com/agentic-access/lightbend-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightbend-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lightbend-com/rules/lightbend-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lightbend-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lightbend-com/json-ld/lightbend-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightbend-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightbend-com/vocabulary/lightbend-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lightbend-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lightbend-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lightbend-com/data-model/lightbend-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightbend-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/lightbend-com/cli/lightbend-com-cli.yml
  title: ''
  type: CLI
  url: cli/lightbend-com-cli.yml
- group: design
  href: https://artifacts.apis.io/lightbend-com/conventions/lightbend-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightbend-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/lightbend-com/sandbox/lightbend-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lightbend-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/lightbend-com/security/lightbend-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lightbend-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lightbend-com/authentication/lightbend-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightbend-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/lightbend-com/lifecycle/lightbend-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/lightbend-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lightbend-com/lifecycle/lightbend-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightbend-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lightbend-com/errors/lightbend-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightbend-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightbend-com/conformance/lightbend-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightbend-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/lightbend-com/overlays/lightbend-com-control-plane-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightbend-com-control-plane-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lightbend-com/llms/lightbend-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightbend-com-llms.txt
- group: build
  href: https://artifacts.apis.io/lightbend-com/mcp/lightbend-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lightbend-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lightbend-com/mcp/lightbend-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightbend-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lightbend-com/well-known/lightbend-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lightbend-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lightbend-com/well-known/lightbend-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightbend-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightbend-com/hosts/lightbend-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lightbend-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/lightbend-com/integrations/lightbend-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lightbend-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lightbend-com/vendors/lightbend-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lightbend-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/lightbend-com/packages/lightbend-com-packages.yml
  title: ''
  type: Packages
  url: packages/lightbend-com-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lightbend.com/
- group: company
  title: ''
  type: Website
  url: https://www.lightbend.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.akka.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.akka.io/getting-started/index.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://doc.akka.io/reference/release-notes.html
- group: build
  title: ''
  type: SDKs
  url: https://akka.io/platform/sdk
- group: company
  title: ''
  type: Blog
  url: https://akka.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightbend
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akka
- group: operate
  title: ''
  type: Support
  url: https://support.akka.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.akka.io/
- group: start
  title: ''
  type: Login
  url: https://console.akka.io/login
- group: company
  title: ''
  type: AboutUs
  url: https://akka.io/about-us
- group: operate
  title: ''
  type: Contact
  url: https://akka.io/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://akka.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akka.io/legal/privacy
- group: auth
  href: https://artifacts.apis.io/lightbend-com/security/lightbend-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lightbend-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lightbend-com/security/lightbend-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightbend-com-domain-security.yml
created: '2026-12-23'
description: 'Lightbend, Inc. — which now does business as Akka (its site''s footer reads "©2026 Lightbend, Inc. dba Akka") — is the company behind Akka, the JVM toolkit and platform for building resilient, elastic, distributed and event-driven systems. Its current offering is the Akka Agentic AI Platform for enterprises: an SDK, CLI and managed platform for building agents, workflows, event-sourced entities and HTTP, gRPC and MCP endpoints, with documentation at doc.akka.io. The legacy www.lightbend.com domain redirects to akka.io.'
image: https://akka.io/hubfs/akka-home/featured-akka-home-scale-ai.png
json_schemas:
- name: ContainerRegistryConfigList
  property_count: 4
  slug: lightbend-com-container-registry-config-list
- name: DeleteOptions
  property_count: 8
  slug: lightbend-com-delete-options
- name: ObjectStorageList
  property_count: 4
  slug: lightbend-com-object-storage-list
- name: ObservabilityList
  property_count: 4
  slug: lightbend-com-observability-list
- name: ServiceConfig
  property_count: 5
  slug: lightbend-com-service-config
- name: Status
  property_count: 8
  slug: lightbend-com-status
jsonld:
- class_count: 120
  name: Lightbend Com Context
  property_count: 218
  slug: lightbend-com-context
layout: provider
mcp_servers:
- description: The Akka CLI ships an [Incubating] Model Context Protocol server ("akka mcp") that "enables AI agents to manage Akka infrastructure through typed tool calls". `akka mcp serve` starts it over stdio for
  name: Akka CLI MCP server
  slug: akka-cli-mcp-server
modified: '2026-12-23'
name: Lightbend
nav: Providers
network: true
overview: 'Lightbend publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Akka Control Plane API, and 1 more. Tagged areas include Company, Akka, Distributed Systems, AI Agents, and JVM.


  The Lightbend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lightbend''s developer surface includes CLI, sandbox, authentication, documentation, getting-started guide, release notes, engineering blog, and 36 more developer resources.'
plans:
- name: Lightbend Plans Pricing
  plan_count: 0
  slug: lightbend-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Lightbend Rate Limits
  slug: lightbend-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Lightbend API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: lightbend-com-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 54.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.82
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 64.1
    developer_ergonomics: 73.8
    discoverability: 81.7
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: Lightbend Authentication
  slug: lightbend-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Lightbend Domain Security
  slug: lightbend-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lightbend Vulnerability Disclosure
  slug: lightbend-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: deploy-service
  slug: lightbend-com-deploy-service
  url: https://artifacts.apis.io/lightbend-com/skills/lightbend-com-deploy-service.md
- name: expose-route
  slug: lightbend-com-expose-route
  url: https://artifacts.apis.io/lightbend-com/skills/lightbend-com-expose-route.md
- name: manage-secrets
  slug: lightbend-com-manage-secrets
  url: https://artifacts.apis.io/lightbend-com/skills/lightbend-com-manage-secrets.md
slug: lightbend-com
tags:
- Company
- Akka
- Distributed Systems
- AI Agents
- JVM
- Reactive
- Microservices
- Event Sourcing
website: https://www.lightbend.com/
---
