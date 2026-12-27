---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: SenderKit Agentic Access
  operation_count: 19
  slug: senderkit-com-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.senderkit.com
  baseurl_source: declared
  description: Inspect the workspace and environment an API key operates in.
  name: SenderKit Context API
  slug: senderkit-com-context-api
- baseURL: https://api.senderkit.com
  baseurl_source: declared
  description: Provision addresses on your workspace's shared receiving domain and read mail sent to them. Requires an API key with the `inbound` scope.
  name: SenderKit Inbound API
  slug: senderkit-com-inbound-api
- baseURL: https://api.senderkit.com
  baseurl_source: declared
  description: Read message history and cancel pending sends.
  name: SenderKit Messages API
  slug: senderkit-com-messages-api
- baseURL: https://api.senderkit.com
  baseurl_source: declared
  description: Dispatch messages.
  name: SenderKit Send API
  slug: senderkit-com-send-api
- baseURL: https://api.senderkit.com
  baseurl_source: declared
  description: Read and render stored templates.
  name: SenderKit Templates API
  slug: senderkit-com-templates-api
artifact_total: 20
asyncapis:
- description: ''
  name: Senderkit Com Webhooks
  slug: senderkit-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/senderkit-com/capabilities/senderkit-com-capability-edges.yml
  title: SenderKit Business Capability Map
  type: CapabilityMap
  url: capabilities/senderkit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/senderkit-com/agentic-access/senderkit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/senderkit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/senderkit-com/plans/senderkit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/senderkit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/senderkit-com/rules/senderkit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/senderkit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/senderkit-com/json-ld/senderkit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/senderkit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/senderkit-com/vocabulary/senderkit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/senderkit-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/senderkit-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/senderkit-com/asyncapi/senderkit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/senderkit-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/senderkit-com/data-model/senderkit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/senderkit-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/senderkit-com/changelog/senderkit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/senderkit-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/senderkit-com/conventions/senderkit-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/senderkit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/senderkit-com/conventions/senderkit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/senderkit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/senderkit-com/authentication/senderkit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/senderkit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/senderkit-com/errors/senderkit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/senderkit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/senderkit-com/conformance/senderkit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/senderkit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/senderkit-com/llms/senderkit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/senderkit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/senderkit-com/a2a/senderkit-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/senderkit-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/senderkit-com/mcp/senderkit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/senderkit-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/senderkit-com/well-known/senderkit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/senderkit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/senderkit-com/hosts/senderkit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/senderkit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/senderkit-com/vendors/senderkit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/senderkit-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/senderkit-com/packages/senderkit-com-packages.yml
  title: ''
  type: Packages
  url: packages/senderkit-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@senderkit/sdk
- group: start
  title: ''
  type: Login
  url: https://www.senderkit.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.senderkit.com/changelog
- group: auth
  href: https://artifacts.apis.io/senderkit-com/security/senderkit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/senderkit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.senderkit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.senderkit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.senderkit.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.senderkit.com/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/senderkit
- group: commercial
  title: ''
  type: Pricing
  url: https://www.senderkit.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.senderkit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.senderkit.com/privacy
created: '2026-11-24'
description: SenderKit provides a messaging layer for modern apps, offering transactional email, SMS, and push notifications through a unified API. It includes a dashboard, template management, versioning, and integrations with providers like Twilio, Amazon SES, Mailgun, and Firebase. The platform features built-in tools for SPF, DMARC, DKIM, and BIMI generation, as well as comprehensive guides and pricing options. Users can start for free without a credit card, and the service emphasizes developer-friendly SDKs for TypeScript, Python, and PHP, along with a CLI and MCP server support.
image: https://www.senderkit.com/og
json_schemas:
- name: InboundDomain
  property_count: 7
  slug: senderkit-com-inbound-domain
- name: InboundMessage
  property_count: 22
  slug: senderkit-com-inbound-message
- name: Message
  property_count: 25
  slug: senderkit-com-message
- name: RawEmailSend
  property_count: 9
  slug: senderkit-com-raw-email-send
- name: RawWebPushSend
  property_count: 7
  slug: senderkit-com-raw-web-push-send
- name: TemplateSend
  property_count: 13
  slug: senderkit-com-template-send
jsonld:
- class_count: 20
  name: Senderkit Com Context
  property_count: 68
  slug: senderkit-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.senderkit.com.
  name: SenderKit MCP Server
  slug: senderkit-com-mcp-yml
modified: '2026-11-24'
name: SenderKit
nav: Providers
network: true
overview: 'SenderKit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Context API, Inbound API, Messages API, and 2 more. Tagged areas include Messaging, Email, SMS, and Push.


  The SenderKit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SenderKit''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, and 28 more developer resources.'
plans:
- name: SenderKit Plans Pricing
  plan_count: 4
  slug: senderkit-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: SenderKit API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 2
  slug: senderkit-com-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.58
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 48.3
    discoverability: 66.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SenderKit Authentication
  slug: senderkit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SenderKit Domain Security
  slug: senderkit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: send-message
  slug: senderkit-com-send-message-skill
  url: https://artifacts.apis.io/senderkit-com/skills/senderkit-com-send-message-skill.md
slug: senderkit-com
tags:
- Messaging
- Email
- SMS
- Push
website: https://www.senderkit.com/
---
