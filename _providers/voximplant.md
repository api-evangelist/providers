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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 152
  human_in_the_loop: 2
  name: Voximplant Agentic Access
  operation_count: 249
  slug: voximplant-agentic-access
  summary_line: 249 operations · 152 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The accounts API from Voximplant, for accounts.
  name: Voximplant Accounts API
  slug: voximplant-accounts-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The applications API from Voximplant, for applications.
  name: Voximplant Applications API
  slug: voximplant-applications-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The authorized-ips API from Voximplant, for authorized-ips.
  name: Voximplant Authorized Ips API
  slug: voximplant-authorized-ips-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The call-lists API from Voximplant, for call-lists.
  name: Voximplant Call Lists API
  slug: voximplant-call-lists-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The callerids API from Voximplant, for callerids.
  name: Voximplant Callerids API
  slug: voximplant-callerids-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The dialogflow-credentials API from Voximplant, for dialogflow-credentials.
  name: Voximplant Dialogflow Credentials API
  slug: voximplant-dialogflow-credentials-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The history API from Voximplant, for history.
  name: Voximplant History API
  slug: voximplant-history-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The invoices API from Voximplant, for invoices.
  name: Voximplant Invoices API
  slug: voximplant-invoices-api
- baseURL: https://platform-api-v2.node13.mx.voximplant.net
  baseurl_source: declared
  description: The Key Value API from Voximplant, for key value.
  name: Voximplant Key Value API
  slug: voximplant-key-value-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The key-value-storage API from Voximplant, for key-value-storage.
  name: Voximplant Key Value Storage API
  slug: voximplant-key-value-storage-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The outboundtestnumbers API from Voximplant, for outboundtestnumbers.
  name: Voximplant Outboundtestnumbers API
  slug: voximplant-outboundtestnumbers-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The phone-numbers API from Voximplant, for phone-numbers.
  name: Voximplant Phone Numbers API
  slug: voximplant-phone-numbers-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The pstn-blacklist API from Voximplant, for pstn-blacklist.
  name: Voximplant Pstn Blacklist API
  slug: voximplant-pstn-blacklist-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The push-credentials API from Voximplant, for push-credentials.
  name: Voximplant Push Credentials API
  slug: voximplant-push-credentials-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The queues API from Voximplant, for queues.
  name: Voximplant Queues API
  slug: voximplant-queues-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The record-storages API from Voximplant, for record-storages.
  name: Voximplant Record Storages API
  slug: voximplant-record-storages-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The regulation-address API from Voximplant, for regulation-address.
  name: Voximplant Regulation Address API
  slug: voximplant-regulation-address-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The role-system API from Voximplant, for role-system.
  name: Voximplant Role System API
  slug: voximplant-role-system-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The rules API from Voximplant, for rules.
  name: Voximplant Rules API
  slug: voximplant-rules-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The scenarios API from Voximplant, for scenarios.
  name: Voximplant Scenarios API
  slug: voximplant-scenarios-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The secrets API from Voximplant, for secrets.
  name: Voximplant Secrets API
  slug: voximplant-secrets-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The sip-registration API from Voximplant, for sip-registration.
  name: Voximplant Sip Registration API
  slug: voximplant-sip-registration-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The sip-white-list API from Voximplant, for sip-white-list.
  name: Voximplant Sip White List API
  slug: voximplant-sip-white-list-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The skills API from Voximplant, for skills.
  name: Voximplant Skills API
  slug: voximplant-skills-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The smartqueue API from Voximplant, for smartqueue.
  name: Voximplant Smartqueue API
  slug: voximplant-smartqueue-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The sms API from Voximplant, for sms.
  name: Voximplant Sms API
  slug: voximplant-sms-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The users API from Voximplant, for users.
  name: Voximplant Users API
  slug: voximplant-users-api
- baseURL: https://platform-api-v2.node13.mx.voximplant.net
  baseurl_source: declared
  description: The WAB Numbers API from Voximplant, for wab numbers.
  name: Voximplant WAB Numbers API
  slug: voximplant-wab-numbers-api
- baseURL: https://api.voximplant.com/platform_api
  baseurl_source: declared
  description: The wab-phone-numbers API from Voximplant, for wab-phone-numbers.
  name: Voximplant Wab Phone Numbers API
  slug: voximplant-wab-phone-numbers-api
artifact_total: 57
common:
- group: agent
  href: https://artifacts.apis.io/voximplant/agentic-access/voximplant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voximplant-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/voximplant/rate-limits/voximplant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voximplant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voximplant/plans/voximplant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voximplant-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voximplant/rules/voximplant-rules.yml
  title: ''
  type: Spectral
  url: rules/voximplant-rules.yml
- group: design
  href: https://artifacts.apis.io/voximplant/json-ld/voximplant-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voximplant-context.jsonld
- group: design
  href: https://artifacts.apis.io/voximplant/vocabulary/voximplant-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voximplant-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voximplant/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voximplant/data-model/voximplant-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voximplant-data-model.yml
- group: build
  href: https://artifacts.apis.io/voximplant/cli/voximplant-cli.yml
  title: ''
  type: CLI
  url: cli/voximplant-cli.yml
- group: operate
  href: https://artifacts.apis.io/voximplant/changelog/voximplant-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voximplant-changelog.yml
- group: design
  href: https://artifacts.apis.io/voximplant/conventions/voximplant-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voximplant-conventions.yml
- group: start
  href: https://artifacts.apis.io/voximplant/sandbox/voximplant-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/voximplant-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/voximplant/lifecycle/voximplant-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/voximplant-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voximplant/lifecycle/voximplant-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voximplant-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voximplant/errors/voximplant-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/voximplant-error-codes.yml
- group: design
  href: https://artifacts.apis.io/voximplant/errors/voximplant-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voximplant-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voximplant/conformance/voximplant-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voximplant-conformance.yml
- group: other
  href: https://artifacts.apis.io/voximplant/overlays/voximplant-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/voximplant-management-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/voximplant/llms/voximplant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voximplant-llms.txt
- group: agent
  href: https://artifacts.apis.io/voximplant/llms/voximplant-ai-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voximplant-ai-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/voximplant/mcp/voximplant-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/voximplant-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/voximplant/mcp/voximplant-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voximplant-mcp.yml
- group: auth
  href: https://artifacts.apis.io/voximplant/well-known/voximplant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voximplant-security.txt
- group: auth
  href: https://artifacts.apis.io/voximplant/well-known/voximplant-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voximplant-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/voximplant/well-known/voximplant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voximplant-well-known.yml
- group: other
  href: https://artifacts.apis.io/voximplant/hosts/voximplant-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voximplant-hosts.yml
- group: build
  href: https://artifacts.apis.io/voximplant/integrations/voximplant-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voximplant-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voximplant/vendors/voximplant-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voximplant-vendors.yml
- group: build
  href: https://artifacts.apis.io/voximplant/packages/voximplant-packages.yml
  title: ''
  type: Packages
  url: packages/voximplant-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://voximplant.com/blog/tag/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://voximplant.com/press
- group: auth
  href: https://artifacts.apis.io/voximplant/authentication/voximplant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voximplant-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voximplant/security/voximplant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voximplant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voximplant/security/voximplant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voximplant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voximplant.com/
- group: docs
  title: ''
  type: Documentation
  url: https://voximplant.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://voximplant.com/docs/references/
- group: start
  title: ''
  type: GettingStarted
  url: https://voximplant.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://voximplant.com/help/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://voximplant.com/help
- group: company
  title: ''
  type: Blog
  url: https://voximplant.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://voximplant.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://manage.voximplant.com/auth/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voximplant.com/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voximplant.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voximplant
- group: operate
  title: ''
  type: StatusPage
  url: https://status.voximplant.com/
- group: auth
  title: ''
  type: Security
  url: https://voximplant.com/security-and-privacy-overview
- group: operate
  title: ''
  type: Community
  url: https://voximplant.com/help/developer-community
- group: agent
  title: ''
  type: LLMsTxt
  url: https://voximplant.com/llms.txt
- group: docs
  title: Voximplant Docs (docs.voximplant.ai)
  type: Documentation
  url: https://docs.voximplant.ai/
created: '2026-12-24'
description: Voximplant is a serverless cloud communications platform (CPaaS) for building voice, video, messaging, SIP trunking and contact center applications, and for connecting voice AI agents (OpenAI Realtime, Gemini Live, ElevenLabs, Deepgram, Dialogflow and others) to real phone calls, SIP and WhatsApp. Developers write call logic as VoxEngine JavaScript scenarios running in Voximplant's cloud, manage accounts, numbers and applications through the HTTP Management API, and embed calling with Web and mobile SDKs. The company has offices in New York, Mexico City, Sao Paulo and Dubai.
image: https://voximplant.com/images/vox-com-opengraph.jpg
json_schemas:
- name: AccountInfoType
  property_count: 49
  slug: voximplant-account-info-type
- name: ACDQueueStatisticsType
  property_count: 20
  slug: voximplant-acdqueue-statistics-type
- name: AddRuleRequest
  property_count: 11
  slug: voximplant-add-rule-request
- name: AttachPhoneNumberRequest
  property_count: 10
  slug: voximplant-attach-phone-number-request
- name: AttachedPhoneInfoType
  property_count: 28
  slug: voximplant-attached-phone-info-type
- name: DelRuleRequest
  property_count: 4
  slug: voximplant-del-rule-request
- name: GetCallHistoryAsyncRequest
  property_count: 22
  slug: voximplant-get-call-history-async-request
- name: GetSQQueuesResult
  property_count: 23
  slug: voximplant-get-sqqueues-result
- name: GetTransactionHistoryAsyncRequest
  property_count: 23
  slug: voximplant-get-transaction-history-async-request
- name: PhoneNumberCountryRegionInfoType
  property_count: 24
  slug: voximplant-phone-number-country-region-info-type
- name: SetRuleInfoRequest
  property_count: 10
  slug: voximplant-set-rule-info-request
- name: UserInfoType
  property_count: 17
  slug: voximplant-user-info-type
jsonld:
- class_count: 120
  name: Voximplant Context
  property_count: 478
  slug: voximplant-context
layout: provider
mcp_servers:
- description: 'Hosted, documentation-search MCP server for docs.voximplant.ai (Fern docs MCP, serverInfo fern-docs-mcp-server 1.0.0). docs.voximplant.ai/llms.txt advertises it: "For AI client integration (Claude Cod'
  name: Voximplant Docs MCP Server
  slug: voximplant-docs-mcp-server
modified: '2026-12-24'
name: Voximplant
nav: Providers
network: true
overview: 'Voximplant publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Accounts API, Applications API, Authorized Ips API, and 26 more. Tagged areas include Company, Communications, CPaaS, Voice, and Video.


  The Voximplant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Voximplant''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 44 more developer resources.'
plans:
- name: Voximplant Plans Pricing
  plan_count: 13
  slug: voximplant-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 11
  name: Voximplant Rate Limits
  slug: voximplant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Voximplant API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 7
  slug: voximplant-rules
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 68.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.28
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 71.5
    discoverability: 86.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 75.9
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Voximplant Authentication
  slug: voximplant-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Voximplant Domain Security
  slug: voximplant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Voximplant Vulnerability Disclosure
  slug: voximplant-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: voximplant-call-history-report
  slug: voximplant-call-history-report
  url: https://artifacts.apis.io/voximplant/skills/voximplant-call-history-report.md
- name: voximplant-create-user
  slug: voximplant-create-user
  url: https://artifacts.apis.io/voximplant/skills/voximplant-create-user.md
- name: voximplant-inbound-call-application
  slug: voximplant-inbound-call-application
  url: https://artifacts.apis.io/voximplant/skills/voximplant-inbound-call-application.md
- name: voximplant-manage-account
  slug: voximplant-manage-account
  url: https://artifacts.apis.io/voximplant/skills/voximplant-manage-account.md
- name: voximplant-order-and-bind-numbers-v2
  slug: voximplant-order-and-bind-numbers-v2
  url: https://artifacts.apis.io/voximplant/skills/voximplant-order-and-bind-numbers-v2.md
- name: voximplant-outbound-call-campaign
  slug: voximplant-outbound-call-campaign
  url: https://artifacts.apis.io/voximplant/skills/voximplant-outbound-call-campaign.md
- name: voximplant-send-sms
  slug: voximplant-send-sms
  url: https://artifacts.apis.io/voximplant/skills/voximplant-send-sms.md
slug: voximplant
tags:
- Company
- Communications
- CPaaS
- Voice
- Video
- Messaging
- SIP
- Telephony
- Voice AI
- Contact Center
website: https://voximplant.com/
---
