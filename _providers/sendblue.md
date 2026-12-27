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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sendblue.com
  baseurl_source: declared
  description: The Sendblue REST API sends and receives iMessage, SMS and RCS messages, manages group chats, contacts, lines, webhooks, lookups and verification. Authentication uses paired sb-api-key-id and sb-api-s
  name: Sendblue API
  slug: sendblue-api
artifact_total: 20
asyncapis:
- description: ''
  name: Sendblue Webhooks
  slug: sendblue-webhooks
common:
- group: design
  href: https://artifacts.apis.io/sendblue/errors/sendblue-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendblue-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/sendblue/rate-limits/sendblue-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendblue-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sendblue/plans/sendblue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendblue-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sendblue/rules/sendblue-rules.yml
  title: ''
  type: Spectral
  url: rules/sendblue-rules.yml
- group: design
  href: https://artifacts.apis.io/sendblue/json-ld/sendblue-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sendblue-context.jsonld
- group: design
  href: https://artifacts.apis.io/sendblue/vocabulary/sendblue-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendblue-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sendblue/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sendblue/asyncapi/sendblue-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendblue-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sendblue/data-model/sendblue-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendblue-data-model.yml
- group: build
  href: https://artifacts.apis.io/sendblue/cli/sendblue-cli.yml
  title: ''
  type: CLI
  url: cli/sendblue-cli.yml
- group: design
  href: https://artifacts.apis.io/sendblue/conventions/sendblue-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendblue-conventions.yml
- group: start
  href: https://artifacts.apis.io/sendblue/sandbox/sendblue-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sendblue-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sendblue.com/
- group: auth
  href: https://artifacts.apis.io/sendblue/security/sendblue-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sendblue-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sendblue/authentication/sendblue-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendblue-authentication.yml
- group: design
  href: https://artifacts.apis.io/sendblue/lifecycle/sendblue-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendblue-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendblue/conformance/sendblue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendblue-conformance.yml
- group: other
  href: https://artifacts.apis.io/sendblue/overlays/sendblue-sendblue-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sendblue-sendblue-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sendblue/llms/sendblue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendblue-llms.txt
- group: build
  href: https://artifacts.apis.io/sendblue/mcp/sendblue-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sendblue-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sendblue/mcp/sendblue-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendblue-mcp.yml
- group: other
  href: https://artifacts.apis.io/sendblue/hosts/sendblue-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sendblue-hosts.yml
- group: build
  href: https://artifacts.apis.io/sendblue/integrations/sendblue-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sendblue-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sendblue/vendors/sendblue-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sendblue-vendors.yml
- group: build
  href: https://artifacts.apis.io/sendblue/packages/sendblue-packages.yml
  title: ''
  type: SDKs
  url: packages/sendblue-packages.yml
- group: build
  href: https://artifacts.apis.io/sendblue/packages/sendblue-packages.yml
  title: ''
  type: Packages
  url: packages/sendblue-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sendblue.com
- group: auth
  href: https://artifacts.apis.io/sendblue/security/sendblue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendblue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sendblue.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sendblue.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sendblue.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sendblue.com/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.sendblue.com/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.sendblue.com/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sendblue.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendblue.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendblue.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.sendblue.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sendblue-api
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sendblue.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.sendblue.com
created: '2026-12-23'
description: Sendblue (Round One, Inc., New York) provides an API for sending and receiving iMessage, SMS, MMS and RCS messages programmatically from dedicated or shared phone lines, aimed at AI agents and sales teams. The REST API at api.sendblue.com covers messaging, group chats, reactions, typing indicators, read receipts, media upload, contacts, line provisioning and usage, number lookups, verification and TOTP, with webhooks for inbound messages, delivery status and calls. Official TypeScript and Python SDKs, a CLI, a local MCP server and a Vercel Chat SDK adapter are published, and the company states SOC 2 Type II, HIPAA and TCPA compliance.
image: https://www.sendblue.com/favicon.ico
json_schemas:
- name: DeleteApiV2MessagesResponse
  property_count: 3
  slug: sendblue-delete-api-v2-messages-response
- name: GetApiV2GroupsResponse
  property_count: 2
  slug: sendblue-get-api-v2-groups-response
- name: GetApiV2VerifyServicesResponse
  property_count: 11
  slug: sendblue-get-api-v2-verify-services-response
- name: PostApiMessagesResponse
  property_count: 29
  slug: sendblue-post-api-messages-response
- name: PostApiV2VerifyServicesResponse
  property_count: 12
  slug: sendblue-post-api-v2-verify-services-response
- name: PutApiV2ContactsResponse
  property_count: 2
  slug: sendblue-put-api-v2-contacts-response
jsonld:
- class_count: 27
  name: Sendblue Context
  property_count: 66
  slug: sendblue-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 2 tools listed.
  name: Sendblue MCP server
  slug: sendblue-mcp-server
modified: '2026-12-23'
name: Sendblue
nav: Providers
network: true
overview: 'Sendblue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, I Message, SMS, and RCS.


  The Sendblue catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sendblue''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: Sendblue Plans Pricing
  plan_count: 4
  slug: sendblue-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 9
  name: Sendblue Rate Limits
  slug: sendblue-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Sendblue API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 2
  slug: sendblue-rules
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 20.4
      score: 25.1
      weight: 0.15
    base: 58.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.53
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 80.8
    discoverability: 71.7
    operational_transparency: 54.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sendblue Authentication
  slug: sendblue-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sendblue Domain Security
  slug: sendblue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sendblue Trust Center
  slug: sendblue-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: sendblue-configure-webhooks
  slug: sendblue-configure-webhooks
  url: https://artifacts.apis.io/sendblue/skills/sendblue-configure-webhooks.md
- name: sendblue-group-messaging
  slug: sendblue-group-messaging
  url: https://artifacts.apis.io/sendblue/skills/sendblue-group-messaging.md
- name: sendblue-manage-contacts
  slug: sendblue-manage-contacts
  url: https://artifacts.apis.io/sendblue/skills/sendblue-manage-contacts.md
- name: sendblue-send-imessage
  slug: sendblue-send-imessage
  url: https://artifacts.apis.io/sendblue/skills/sendblue-send-imessage.md
slug: sendblue
tags:
- Company
- Messaging
- I Message
- SMS
- RCS
- AI Agents
- Communications
- CRM
website: https://www.sendblue.com
---
