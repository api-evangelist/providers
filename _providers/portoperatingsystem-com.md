---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 5
  name: Port OS Agentic Access
  operation_count: 83
  slug: portoperatingsystem-com-agentic-access
  summary_line: 83 operations · 41 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Use access control to decide who can do what with a resource. Rules grant or deny permissions on a resource to principals. You can also evaluate a rule to check what a principal is allowed to do.
  name: Port OS Access control API
  slug: portoperatingsystem-com-access-control-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Auth Links are a way to link an endpoint to a plugin.
  name: Port OS Auth Links API
  slug: portoperatingsystem-com-auth-links-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Use clients when you build an application that signs in to Port OS with OAuth and need to register it, rotate its secrets, or remove it. Clients are applications that can interact with Port OS.
  name: Port OS Clients API
  slug: portoperatingsystem-com-clients-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: An endpoint group route is a way for a gropu of devices to be controlled at the same time.
  name: Port OS Endpoint Group Routes API
  slug: portoperatingsystem-com-endpoint-group-routes-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: An endpoint group is a way to group a set of endpoints.
  name: Port OS Endpoint Groups API
  slug: portoperatingsystem-com-endpoint-groups-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Endpoint Simulators lets customers simulate endpoints to test out their flows and integrations. Use endpoint simulators whenever you want to make sure that things work before you buy real devices. For
  name: Port OS Endpoint Simulators API
  slug: portoperatingsystem-com-endpoint-simulators-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: 'An endpoint is a device or service you can act on, such as a phone, TV, lightbulb or vacuum. Customers interact with endpoints whenever they want to control their lights or find where their phone is. '
  name: Port OS Endpoints API
  slug: portoperatingsystem-com-endpoints-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: 'Media in Port OS represents content that can be played on devices, like: - Music - Movies and TV shows - Podcasts - Alarms'
  name: Port OS Media API
  slug: portoperatingsystem-com-media-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Port OS allows you to send messages to things. By sending messages to endpoints, customers can turn off lights, play music, etc. A message is an object that is sent around in port OS between different
  name: Port OS Messages API
  slug: portoperatingsystem-com-messages-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Use OAuth flows to sign a person or an agent in to Port OS and get an access token for the other APIs. Port OS requires authorization for calls against its APIs. It uses OAuth to issue the tokens that
  name: Port OS OAuth flows API
  slug: portoperatingsystem-com-oauth-flows-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: A plugin is a receiver of messages. A plugin could be an HTTP connection, android device messenger, an MQTT connection, or anything else. Messages sent to endpoints are propagated through plugins.
  name: Port OS Plugins API
  slug: portoperatingsystem-com-plugins-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Use principals when you manage who can act in Port OS. Principals are people, endpoints, or organizations. They can perform actions on resources, and can be granted permissions to access resources.
  name: Port OS Principals API
  slug: portoperatingsystem-com-principals-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Typed relationships between port resources.
  name: Port OS Relationships API
  slug: portoperatingsystem-com-relationships-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: A route is a part of an endpoint that denotes what types of interfaces the endpoint can support from a specific plugin. Additionally, a route may describe the endpoint with metadata such as names, man
  name: Port OS Routes API
  slug: portoperatingsystem-com-routes-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Use secrets to store a credential that Port OS needs to keep for you, such as a key a plugin uses to call a provider. A secret is a type of storage credential.
  name: Port OS Secrets API
  slug: portoperatingsystem-com-secrets-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: When a message gets sent to port OS, you may want to listen to it. Customers can enable a subscription for a customer's events, and have the subscription published to a flow, a plugin, or endpoint. Th
  name: Port OS Subscriptions API
  slug: portoperatingsystem-com-subscriptions-api
- baseURL: https://api.portoperatingsystem.com
  baseurl_source: declared
  description: Use tokens when you already have credentials and need an access token, or when you want to manage the long-lived tokens you hand to a CLI, device automation or agent. Tokens are JWTs vended by princip
  name: Port OS Tokens API
  slug: portoperatingsystem-com-tokens-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/portoperatingsystem-com/agentic-access/portoperatingsystem-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portoperatingsystem-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/portoperatingsystem-com/plans/portoperatingsystem-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portoperatingsystem-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/portoperatingsystem-com/rules/portoperatingsystem-com-rules.yml
  title: ''
  type: Spectral
  url: rules/portoperatingsystem-com-rules.yml
- group: design
  href: https://artifacts.apis.io/portoperatingsystem-com/json-ld/portoperatingsystem-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portoperatingsystem-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/portoperatingsystem-com/vocabulary/portoperatingsystem-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portoperatingsystem-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/portoperatingsystem-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/portoperatingsystem-com/data-model/portoperatingsystem-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portoperatingsystem-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/portoperatingsystem-com/cli/portoperatingsystem-com-cli.yml
  title: ''
  type: CLI
  url: cli/portoperatingsystem-com-cli.yml
- group: design
  href: https://artifacts.apis.io/portoperatingsystem-com/conventions/portoperatingsystem-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/portoperatingsystem-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/portoperatingsystem-com/conventions/portoperatingsystem-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/portoperatingsystem-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/portoperatingsystem-com/authentication/portoperatingsystem-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portoperatingsystem-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/portoperatingsystem-com/errors/portoperatingsystem-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portoperatingsystem-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/portoperatingsystem-com/conformance/portoperatingsystem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portoperatingsystem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/portoperatingsystem-com/llms/portoperatingsystem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portoperatingsystem-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/portoperatingsystem-com/well-known/portoperatingsystem-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/portoperatingsystem-com-security.txt
- group: agent
  href: https://artifacts.apis.io/portoperatingsystem-com/well-known/portoperatingsystem-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portoperatingsystem-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/portoperatingsystem-com/hosts/portoperatingsystem-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/portoperatingsystem-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/portoperatingsystem-com/vendors/portoperatingsystem-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/portoperatingsystem-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portoperatingsystem.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://github.com/portpowered/support/issues
- group: auth
  title: ''
  type: Security
  url: https://portoperatingsystem.com/security/
- group: build
  title: ''
  type: SDKs
  url: https://portoperatingsystem.com/products/sdks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portoperatingsystem.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://portoperatingsystem.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://portoperatingsystem.com/api/media/
- group: start
  title: ''
  type: Login
  url: https://portoperatingsystem.com/sign-in/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/portpowered/portos-plugin-releases/releases/latest
- group: company
  title: ''
  type: Blog
  url: https://portoperatingsystem.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://portoperatingsystem.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/portoperatingsystem-com/scopes/portoperatingsystem-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/portoperatingsystem-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/portoperatingsystem-com/security/portoperatingsystem-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/portoperatingsystem-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/portoperatingsystem-com/security/portoperatingsystem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portoperatingsystem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portoperatingsystem.com
- group: docs
  title: ''
  type: Documentation
  url: https://portoperatingsystem.com/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/portpowered
created: '2026-12-21'
description: Port OS provides a free, open‑cloud smart‑home MCP server that integrates with AI assistants like Claude, ChatGPT, and Grok. It supports popular devices such as Philips Hue, Tuya, Sonos, Ring, Roborock, Apple Find My, and more, offering a no‑install solution for home automation enthusiasts. The platform offers APIs for device control, status monitoring, and AI‑driven interactions, enabling developers to build custom integrations and extensions.
image: https://portoperatingsystem.com/og/site.png
json_schemas:
- name: EndpointGroup
  property_count: 14
  slug: portoperatingsystem-com-endpoint-group
- name: EndpointQueryRequest
  property_count: 5
  slug: portoperatingsystem-com-endpoint-query-request
- name: Endpoint
  property_count: 16
  slug: portoperatingsystem-com-endpoint
- name: OAuthClient
  property_count: 29
  slug: portoperatingsystem-com-oauth-client
- name: Route
  property_count: 17
  slug: portoperatingsystem-com-route
- name: UpsertOAuthClientRequest
  property_count: 20
  slug: portoperatingsystem-com-upsert-oauth-client-request
jsonld:
- class_count: 120
  name: Portoperatingsystem Com Context
  property_count: 189
  slug: portoperatingsystem-com-context
layout: provider
modified: '2026-12-21'
name: Port OS
nav: Providers
network: true
overview: 'Port OS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Access control API, Auth Links API, Clients API, and 14 more. Tagged areas include Smart Home, Open Source, AI Integration, Home Automation, and MCP.


  The Port OS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Port OS''s developer surface includes CLI, authentication, support, pricing, changelog, engineering blog, getting-started guide, and 28 more developer resources.'
plans:
- name: Port OS Plans Pricing
  plan_count: 1
  slug: portoperatingsystem-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Port OS API Rules
  rule_count: 64
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 13
  slug: portoperatingsystem-com-rules
scopes:
- name: Port OS Scopes
  scope_count: 14
  slug: portoperatingsystem-com-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.81
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 57.6
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Port OS Authentication
  slug: portoperatingsystem-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Port OS Domain Security
  slug: portoperatingsystem-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Port OS Vulnerability Disclosure
  slug: portoperatingsystem-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: portoperatingsystem-com-create-oauth-client-with-secret
  slug: portoperatingsystem-com-create-oauth-client-with-secret
  url: https://artifacts.apis.io/portoperatingsystem-com/skills/portoperatingsystem-com-create-oauth-client-with-secret.md
- name: portoperatingsystem-com-manage-route
  slug: portoperatingsystem-com-manage-route
  url: https://artifacts.apis.io/portoperatingsystem-com/skills/portoperatingsystem-com-manage-route.md
- name: portoperatingsystem-com-send-message-request
  slug: portoperatingsystem-com-send-message-request
  url: https://artifacts.apis.io/portoperatingsystem-com/skills/portoperatingsystem-com-send-message-request.md
- name: portoperatingsystem-com-subscription-management
  slug: portoperatingsystem-com-subscription-management
  url: https://artifacts.apis.io/portoperatingsystem-com/skills/portoperatingsystem-com-subscription-management.md
- name: portoperatingsystem-com-upsert-and-retrieve-endpoint
  slug: portoperatingsystem-com-upsert-and-retrieve-endpoint
  url: https://artifacts.apis.io/portoperatingsystem-com/skills/portoperatingsystem-com-upsert-and-retrieve-endpoint.md
slug: portoperatingsystem-com
tags:
- Smart Home
- Open Source
- AI Integration
- Home Automation
- MCP
website: https://portoperatingsystem.com
---
