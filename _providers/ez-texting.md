---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: EZ Texting Agentic Access
  operation_count: 57
  slug: ez-texting-agentic-access
  summary_line: 57 operations · 33 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Blocks API from EZ Texting, for blocks.
  name: EZ Texting Blocks API
  slug: ez-texting-blocks-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Contact Fields API from EZ Texting, for contact fields.
  name: EZ Texting Contact Fields API
  slug: ez-texting-contact-fields-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Contact Groups API from EZ Texting, for contact groups.
  name: EZ Texting Contact Groups API
  slug: ez-texting-contact-groups-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Contacts API from EZ Texting, for contacts.
  name: EZ Texting Contacts API
  slug: ez-texting-contacts-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Conversations API from EZ Texting, for conversations.
  name: EZ Texting Conversations API
  slug: ez-texting-conversations-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Credits API from EZ Texting, for credits.
  name: EZ Texting Credits API
  slug: ez-texting-credits-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Keywords API from EZ Texting, for keywords.
  name: EZ Texting Keywords API
  slug: ez-texting-keywords-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Media Files API from EZ Texting, for media files.
  name: EZ Texting Media Files API
  slug: ez-texting-media-files-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Message Reports API from EZ Texting, for message reports.
  name: EZ Texting Message Reports API
  slug: ez-texting-message-reports-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Message Templates API from EZ Texting, for message templates.
  name: EZ Texting Message Templates API
  slug: ez-texting-message-templates-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Messages API from EZ Texting, for messages.
  name: EZ Texting Messages API
  slug: ez-texting-messages-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Tokens API from EZ Texting, for tokens.
  name: EZ Texting Tokens API
  slug: ez-texting-tokens-api
- baseURL: a.eztexting.com
  baseurl_source: spec
  description: The Webhooks API from EZ Texting, for webhooks.
  name: EZ Texting Webhooks API
  slug: ez-texting-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Ez Texting Webhooks
  slug: ez-texting-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ez-texting/capabilities/ez-texting-capability-edges.yml
  title: EZ Texting Business Capability Map
  type: CapabilityMap
  url: capabilities/ez-texting-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ez-texting/agentic-access/ez-texting-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ez-texting-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ez-texting/rate-limits/ez-texting-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ez-texting-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ez-texting/plans/ez-texting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ez-texting-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ez-texting/rules/ez-texting-rules.yml
  title: ''
  type: Spectral
  url: rules/ez-texting-rules.yml
- group: design
  href: https://artifacts.apis.io/ez-texting/json-ld/ez-texting-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ez-texting-context.jsonld
- group: design
  href: https://artifacts.apis.io/ez-texting/vocabulary/ez-texting-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ez-texting-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ez-texting/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ez-texting/asyncapi/ez-texting-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ez-texting-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ez-texting/data-model/ez-texting-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ez-texting-data-model.yml
- group: design
  href: https://artifacts.apis.io/ez-texting/conventions/ez-texting-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ez-texting-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.eztexting.com/
- group: auth
  href: https://artifacts.apis.io/ez-texting/authentication/ez-texting-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ez-texting-authentication.yml
- group: design
  href: https://artifacts.apis.io/ez-texting/lifecycle/ez-texting-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ez-texting-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ez-texting/errors/ez-texting-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ez-texting-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ez-texting/conformance/ez-texting-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ez-texting-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ez-texting/llms/ez-texting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ez-texting-llms.txt
- group: agent
  href: https://artifacts.apis.io/ez-texting/well-known/ez-texting-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ez-texting-well-known.yml
- group: other
  href: https://artifacts.apis.io/ez-texting/hosts/ez-texting-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ez-texting-hosts.yml
- group: other
  href: https://artifacts.apis.io/ez-texting/vendors/ez-texting-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ez-texting-vendors.yml
- group: build
  href: https://artifacts.apis.io/ez-texting/packages/ez-texting-packages.yml
  title: ''
  type: SDKs
  url: packages/ez-texting-packages.yml
- group: build
  href: https://artifacts.apis.io/ez-texting/packages/ez-texting-packages.yml
  title: ''
  type: Packages
  url: packages/ez-texting-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eztexting.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eztexting.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.eztexting.com/features/signup-forms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eztexting.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eztexting.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.eztexting.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.eztexting.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eztexting
- group: auth
  href: https://artifacts.apis.io/ez-texting/scopes/ez-texting-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ez-texting-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ez-texting/security/ez-texting-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ez-texting-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ez-texting/security/ez-texting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ez-texting-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eztexting.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.eztexting.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.eztexting.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.eztexting.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.eztexting.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.eztexting.com/support
created: '2026-12-01'
description: EZ Texting provides SMS marketing services that enable businesses to send mass text messages, automate workflows, and engage customers through features like RCS, two‑way texting, AI‑powered compose and reply, and integrations via a robust SMS API. The platform offers tools for appointments, donations, alerts, and industry‑specific solutions, helping companies across retail, automotive, nonprofit, and education sectors improve communication and drive growth.
image: https://www.eztexting.com/sites/default/files/styles/social_media/public/2026-04/ez-texting-sms-marketing-q2-26.png
json_schemas:
- name: ContactGroupCreateRequest
  property_count: 5
  slug: ez-texting-contact-group-create-request
- name: Contact
  property_count: 16
  slug: ez-texting-contact
- name: ContactUpsertRequest
  property_count: 13
  slug: ez-texting-contact-upsert-request
- name: MessageCreateRequest
  property_count: 11
  slug: ez-texting-message-create-request
- name: MessageDetails
  property_count: 7
  slug: ez-texting-message-details
- name: PageResponseMessageReportResponse
  property_count: 6
  slug: ez-texting-page-response-message-report-response
jsonld:
- class_count: 56
  name: Ez Texting Context
  property_count: 106
  slug: ez-texting-context
layout: provider
modified: '2026-12-01'
name: EZ Texting
nav: Providers
network: true
overview: 'EZ Texting publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Blocks API, Contact Fields API, Contact Groups API, and 10 more. Tagged areas include SMS, Marketing, Communications, and Automation.


  The EZ Texting catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  EZ Texting''s developer surface includes authentication, signup flow, pricing, engineering blog, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: EZ Texting Plans Pricing
  plan_count: 4
  slug: ez-texting-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: EZ Texting Rate Limits
  slug: ez-texting-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: EZ Texting API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 4
  slug: ez-texting-rules
scopes:
- name: EZ Texting Scopes
  scope_count: 2
  slug: ez-texting-scopes
  summary_line: 2 scopes · password
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.72
  coverage:
    artifact_dirs: 30
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 78.5
    developer_ergonomics: 45.9
    discoverability: 57.1
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: EZ Texting Authentication
  slug: ez-texting-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EZ Texting Domain Security
  slug: ez-texting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: EZ Texting Trust Center
  slug: ez-texting-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 4
skills:
- name: ez-texting-contacts-sync
  slug: ez-texting-contacts-sync
  url: https://artifacts.apis.io/ez-texting/skills/ez-texting-contacts-sync.md
- name: ez-texting-conversation-management
  slug: ez-texting-conversation-management
  url: https://artifacts.apis.io/ez-texting/skills/ez-texting-conversation-management.md
- name: ez-texting-manage-webhook-subscriptions
  slug: ez-texting-manage-webhook-subscriptions
  url: https://artifacts.apis.io/ez-texting/skills/ez-texting-manage-webhook-subscriptions.md
- name: ez-texting-send-message
  slug: ez-texting-send-message
  url: https://artifacts.apis.io/ez-texting/skills/ez-texting-send-message.md
slug: ez-texting
tags:
- SMS
- Marketing
- Communications
- Automation
website: https://www.eztexting.com/
---
