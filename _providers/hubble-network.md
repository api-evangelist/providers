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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Hubble Network Agentic Access
  operation_count: 40
  slug: hubble-network-agentic-access
  summary_line: 40 operations · 20 acting
api_count: 2
apis:
- baseURL: https://api.hubble.com
  baseurl_source: declared
  description: The API Keys API from Hubble Network — 4 operation(s) for api keys.
  name: Hubble Network API Keys API
  phrasing_intents:
  - id: validate-api-key
    intent: Check that an API key is valid
    question: How can I confirm the API key I'm using still works for my organization?
  - id: provision-api-key
    intent: Create a new API key
    question: How do I create a new API key with only certain scopes?
  - id: list-api-keys
    intent: List an organization's API keys
    question: Which API keys are currently active for my organization?
  - id: delete-api-key
    intent: Permanently delete an API key
    question: How do I permanently remove an API key that's no longer needed?
  - id: update-api-key
    intent: Rename, rescope or change an API key's expiry
    question: Can I change the scopes on an existing API key without issuing a new one?
  - id: list-key-scopes
    intent: List the scopes an API key can be granted
    question: What authorization scopes are available to assign to an API key?
  phrasing_ops: 6
  slug: hubble-network-api-keys-api
- baseURL: https://api.hubble.com
  baseurl_source: declared
  description: The Billing API from Hubble Network — 6 operation(s) for billing.
  name: Hubble Network Billing API
  phrasing_intents:
  - id: get-recent-invoices
    intent: List recent invoices
    question: Where can I see my organization's most recent invoices?
  - id: get-invoice-pdf
    intent: Download an invoice as a PDF
    question: How do I get a PDF copy of a specific invoice?
  - id: get-billing-usage
    intent: Check current billing usage
    question: How much billable usage has my organization racked up recently?
  - id: get-billing-active-devices
    intent: List devices billed as active this period
    question: Which devices count as active in the current billing period?
  phrasing_ops: 4
  slug: hubble-network-billing-api
- baseURL: https://api.hubble.com
  baseurl_source: declared
  description: The Devices API from Hubble Network — 3 operation(s) for devices.
  name: Hubble Network Devices API
  phrasing_intents:
  - id: register-new-devices
    intent: Register new devices in bulk
    question: How do I register a batch of new devices with the right encryption key length?
  phrasing_ops: 1
  slug: hubble-network-devices-api
- baseURL: https://api.hubble.com
  baseurl_source: declared
  description: The Organizations API from Hubble Network — 4 operation(s) for organizations.
  name: Hubble Network Organizations API
  phrasing_intents:
  - id: update-organization-metadata
    intent: Update organization details
    question: How do I change my organization's name or mailing address?
  - id: retrieve-organization-metadata
    intent: View organization details
    question: What name, address and contact info does my organization have on file?
  - id: list-users-in-organization
    intent: List members of an organization
    question: Who are the users in my organization?
  - id: add-user-to-organization
    intent: Add a user directly to the organization
    question: How do I add someone to my organization right away without sending an invite?
  - id: update-user-in-organization
    intent: Change a member's name or role
    question: How do I change an existing member's role in my organization?
  - id: delete-user-from-organization
    intent: Remove a user from the organization
    question: How do I remove a team member who has left the company?
  - id: list-pending-invites
    intent: List pending invitations
    question: Which invitations to my organization haven't been accepted yet?
  - id: invite-user-to-organization
    intent: Invite someone to join the organization
    question: How do I send an invitation for a colleague to join my organization?
  phrasing_ops: 9
  slug: hubble-network-organizations-api
- baseURL: https://api.hubble.com
  baseurl_source: declared
  description: The Packet Webhooks API from Hubble Network — 3 operation(s) for packet webhooks.
  name: Hubble Network Packet Webhooks API
  phrasing_intents:
  - id: create-webhook-endpoint
    intent: Register a webhook for packet data
    question: How do I get packet data pushed to my own server as it arrives?
  - id: list-registered-webhooks
    intent: List registered webhooks
    question: Which webhook endpoints are set up to receive my packet data?
  - id: update-webhook-endpoint
    intent: Change a webhook's URL, name or batch size
    question: How do I point an existing webhook at a new URL?
  - id: delete-webhook-endpoint
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving any more packet traffic?
  - id: test-webhook-endpoint
    intent: Send a test packet batch to a webhook
    question: How can I check that my webhook receives and authenticates packet deliveries correctly?
  phrasing_ops: 5
  slug: hubble-network-packet-webhooks-api
- baseURL: https://api.hubble.com
  baseurl_source: declared
  description: The Packets API from Hubble Network — 2 operation(s) for packets.
  name: Hubble Network Packets API
  phrasing_intents:
  - id: retrieve-organization-packets
    intent: Retrieve or stream device packets
    question: How do I pull the packets my devices have sent to the network?
  - id: packet-webhook-example
    intent: See the packet batch format a webhook receives
    question: What does the payload look like when packet batches are posted to my webhook?
  phrasing_ops: 2
  slug: hubble-network-packets-api
- baseURL: https://api.hubble.com
  baseurl_source: declared
  description: The Platform Metrics API from Hubble Network — 4 operation(s) for platform metrics.
  name: Hubble Network Platform Metrics API
  phrasing_intents:
  - id: get-api-metrics
    intent: View API request metrics
    question: How many API requests has my organization made, and what's the success rate?
  - id: get-packet-metrics
    intent: View packet volume metrics
    question: How many packets have my devices delivered over the past week?
  - id: get-webhook-metrics
    intent: View webhook delivery metrics
    question: What's the success rate of webhook deliveries to my endpoints?
  - id: get-device-metrics
    intent: Track active and registered device counts
    question: How many of my registered devices have never been active?
  phrasing_ops: 4
  slug: hubble-network-platform-metrics-api
- baseURL: https://api.hubble.com
  baseurl_source: declared
  description: The Satellite API from Hubble Network — 2 operation(s) for satellite.
  name: Hubble Network Satellite API
  phrasing_intents:
  - id: get-satellite-ephemeris
    intent: Get TLE ephemeris for all satellites
    question: Where do I get the TLE orbital data for every operational satellite in my org?
  - id: get-upcoming-satellite-passes
    intent: Predict upcoming satellite passes
    question: When will a satellite pass over my ground station next?
  phrasing_ops: 2
  slug: hubble-network-satellite-api
artifact_total: 39
asyncapis:
- description: ''
  name: Hubble Network Packet Webhooks
  slug: hubble-network-packet-webhooks
collections:
- collection_type: open
  name: Hubble Platform API Keys API
  slug: open-hubble-network-api-keys-api
- collection_type: open
  name: Hubble Platform Billing API
  slug: open-hubble-network-billing-api
- collection_type: open
  name: Hubble Platform Devices API
  slug: open-hubble-network-devices-api
- collection_type: open
  name: Hubble Platform Organizations API
  slug: open-hubble-network-organizations-api
- collection_type: open
  name: Hubble Platform Packet Webhooks API
  slug: open-hubble-network-packet-webhooks-api
- collection_type: open
  name: Hubble Platform Packets API
  slug: open-hubble-network-packets-api
- collection_type: open
  name: Hubble Platform Platform Metrics API
  slug: open-hubble-network-platform-metrics-api
common:
- group: other
  href: https://artifacts.apis.io/hubble-network/capabilities/hubble-network-capability-edges.yml
  title: Hubble Network Business Capability Map
  type: CapabilityMap
  url: capabilities/hubble-network-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hubble-network/agentic-access/hubble-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hubble-network-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hubble-network/security/hubble-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hubble-network-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hubble-network/authentication/hubble-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hubble-network-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hubble.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hubble.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://hubble.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://hubble.com/docs/api-specification/hubble-platform-api
- group: start
  title: ''
  type: GettingStarted
  url: https://hubble.com/docs/intro
- group: operate
  title: ''
  type: Support
  url: https://hubble.com/docs/support
- group: operate
  title: ''
  type: Community
  url: https://github.com/HubbleNetwork/community-discussions
- group: company
  title: ''
  type: Blog
  url: https://hubble.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HubbleNetwork
- group: commercial
  title: ''
  type: Pricing
  url: https://hubble.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dash.hubble.com/create-account
- group: start
  title: ''
  type: Login
  url: https://dash.hubble.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hubble.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hubble.com/legal/privacy-policy
- group: operate
  title: ''
  type: SLA
  url: https://hubble.com/legal/sla
- group: other
  title: ''
  type: CoverageMap
  url: https://network.hubble.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hubble.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://hubble.com/docs/release-notes
- group: operate
  href: https://artifacts.apis.io/hubble-network/changelog/hubble-network-changelog.yml
  title: Structured changelog artifact
  type: ChangeLog
  url: changelog/hubble-network-changelog.yml
- group: operate
  title: Versioning and deprecation policy (minimum 1-year support window)
  type: Deprecation
  url: https://hubble.com/docs/api-specification/hubble-platform-api
- group: design
  href: https://artifacts.apis.io/hubble-network/lifecycle/hubble-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hubble-network-lifecycle.yml
- group: auth
  title: Vulnerability handling and disclosure policy
  type: Security
  url: https://hubble.com/docs/security/sdk/vulnerability-handling
- group: auth
  href: https://artifacts.apis.io/hubble-network/security/hubble-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hubble-network-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/hubble-network/packages/hubble-network-packages.yml
  title: ''
  type: Packages
  url: packages/hubble-network-packages.yml
- group: build
  href: https://artifacts.apis.io/hubble-network/packages/hubble-network-packages.yml
  title: ''
  type: SDKs
  url: packages/hubble-network-packages.yml
- group: build
  href: https://artifacts.apis.io/hubble-network/cli/hubble-network-cli.yml
  title: ''
  type: CLI
  url: cli/hubble-network-cli.yml
- group: start
  href: https://artifacts.apis.io/hubble-network/sandbox/hubble-network-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hubble-network-sandbox.yml
- group: design
  href: https://artifacts.apis.io/hubble-network/conventions/hubble-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hubble-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/hubble-network/conformance/hubble-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hubble-network-conformance.yml
- group: design
  href: https://artifacts.apis.io/hubble-network/errors/hubble-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hubble-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hubble-network/data-model/hubble-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hubble-network-data-model.yml
- group: build
  href: https://artifacts.apis.io/hubble-network/examples/hubble-network-platform-examples.yml
  title: ''
  type: Examples
  url: examples/hubble-network-platform-examples.yml
- group: operate
  href: https://artifacts.apis.io/hubble-network/rate-limits/hubble-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hubble-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hubble-network/plans/hubble-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hubble-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hubble-network/asyncapi/hubble-network-packet-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hubble-network-packet-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hubble-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hubble-network/skills/hubble-network-cloud-api-SKILL.md
  title: hubble-cloud-api (Hubble-published Claude Code skill)
  type: AgentSkill
  url: skills/hubble-network-cloud-api-SKILL.md
- group: agent
  href: https://artifacts.apis.io/hubble-network/llms/hubble-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hubble-network-llms.txt
- group: other
  href: https://artifacts.apis.io/hubble-network/overlays/hubble-network-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hubble-network-platform-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/hubble-network/scopes/hubble-network-scopes.yml
  title: API key authorization scopes (16) — not OAuth 2.0
  type: Scopes
  url: scopes/hubble-network-scopes.yml
- group: agent
  href: https://artifacts.apis.io/hubble-network/mcp/hubble-network-mcp.yml
  title: Derived candidate MCP tool list — Hubble publishes NO hosted MCP server
  type: MCPServerCandidate
  url: mcp/hubble-network-mcp.yml
- group: build
  href: https://artifacts.apis.io/hubble-network/mcp/hubble-network-tool-crosswalk.yml
  title: Agent-surface to REST crosswalk — Hubble's own Agent Skill covers 34 of 39 operations, all on the legacy /api alias
  type: ToolCrosswalk
  url: mcp/hubble-network-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hubble-network/well-known/hubble-network-well-known.yml
  title: /.well-known/ probe results — nothing published on any Hubble host
  type: WellKnownProbe
  url: well-known/hubble-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/hubble-network/privacy/hubble-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hubble-network-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/hubble-network/deprecation/hubble-network-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/hubble-network-deprecation-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hubblenetwork/agent-plugins
created: '2026-08-04'
description: 'Hubble Network is a Seattle-based IoT connectivity company, founded in 2021 by Alex Haro (Life360) and Ben Wild (Amazon Sidewalk), building a dual-stack global network that any standard Bluetooth Low Energy 5.0+ chip can reach with no modem and no custom radio hardware. The Terrestrial Network aggregates 100M+ BLE scanning gateways across 2,500+ cities, and a low-Earth-orbit Satellite Network is rolling out on the same silicon. The platform is built API-first: the Hubble Platform (Cloud) API at api.hubble.com covers device registration and lifecycle, encrypted packet retrieval and streaming, packet webhooks, platform metrics, organization and user administration, scoped API keys, and billing. Hubble publishes a public OpenAPI definition, an open-source Device SDK in C, a Python SDK/CLI, gateway SDKs for Linux, iOS and Android, and an official Claude Code agent skill for its Cloud API.'
finops:
- has_sources: true
  method: derived
  name: Hubble Network Finops
  primary_unit: device
  service_category: ''
  slug: hubble-network-finops
  template: false
image: https://hubble.com/favicon.ico
json_schemas:
- name: Hubble API Key
  property_count: 5
  slug: hubble-network-api-key
- name: Hubble Billing Subscription
  property_count: 9
  slug: hubble-network-billing-subscription
- name: Hubble Device
  property_count: 8
  slug: hubble-network-device
- name: Hubble Error Response
  property_count: 3
  slug: hubble-network-error
- name: Hubble Invitation
  property_count: 5
  slug: hubble-network-invitation
- name: Hubble Organization User
  property_count: 8
  slug: hubble-network-organization-user
- name: Hubble Organization
  property_count: 7
  slug: hubble-network-organization
- name: Hubble Packet Batch
  property_count: 1
  slug: hubble-network-packet-batch
- name: Hubble Packet
  property_count: 4
  slug: hubble-network-packet
- name: Hubble Packet Webhook
  property_count: 6
  slug: hubble-network-webhook
layout: provider
modified: '2026-08-04'
name: Hubble Network
nav: Providers
network: true
overview: 'Hubble Network publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Keys API, Billing API, Devices API, and 5 more. Tagged areas include Company, IoT, Bluetooth, Satellite, and Connectivity.


  The Hubble Network catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hubble Network''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 43 more developer resources.'
plans:
- name: Hubble Network Plans Pricing
  plan_count: 3
  slug: hubble-network-plans-pricing
- name: Hubble Network Price Estimates
  plan_count: 0
  slug: hubble-network-price-estimates
random_paper: 9
rate_limits:
- limit_count: 7
  name: Hubble Network Rate Limits
  slug: hubble-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Hubble Network API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 10
  slug: hubble-network-rules
scopes:
- name: Hubble Network Scopes
  scope_count: 16
  slug: hubble-network-scopes
  summary_line: 16 scopes
score:
  band: exemplar
  composite: 72.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.8
  coverage:
    artifact_dirs: 42
    catalog_earned: 77.5
    catalog_earned_first_party: 24.0
    catalog_gap: 37.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 73.3
    developer_ergonomics: 86.0
    discoverability: 73.2
    operational_transparency: 95.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 72.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hubble-network/hubble-network-2026-08-17T075400.png
security:
- kind: authentication
  name: Hubble Network Authentication
  slug: hubble-network-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hubble Network Domain Security
  slug: hubble-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hubble Network Vulnerability Disclosure
  slug: hubble-network-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: hubble-cloud-api
  slug: hubble-network-cloud-api-SKILL
  url: https://artifacts.apis.io/hubble-network/skills/hubble-network-cloud-api-SKILL.md
- name: hubble-network-configure-packet-webhook
  slug: hubble-network-configure-packet-webhook
  url: https://artifacts.apis.io/hubble-network/skills/hubble-network-configure-packet-webhook.md
- name: hubble-network-onboard-devices-and-pull-packets
  slug: hubble-network-onboard-devices-and-pull-packets
  url: https://artifacts.apis.io/hubble-network/skills/hubble-network-onboard-devices-and-pull-packets.md
slug: hubble-network
tags:
- Company
- IoT
- Bluetooth
- Satellite
- Connectivity
- Asset Tracking
- Devices
- Networks
- Telemetry
- Logistics
website: https://hubble.com/
---
