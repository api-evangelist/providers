---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: SleekFlow Agentic Access
  operation_count: 27
  slug: sleekflow-agentic-access
  summary_line: 27 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.sleekflow.io
  baseurl_source: declared
  description: Manage company records.
  name: SleekFlow Companies API
  slug: sleekflow-companies-api
- baseURL: https://api.sleekflow.io
  baseurl_source: declared
  description: Create, read, search, update, and delete contacts.
  name: SleekFlow Contacts API
  slug: sleekflow-contacts-api
- baseURL: https://api.sleekflow.io
  baseurl_source: declared
  description: Read conversations and update conversation assignment.
  name: SleekFlow Conversations API
  slug: sleekflow-conversations-api
- baseURL: https://api.sleekflow.io
  baseurl_source: declared
  description: Manage contact lists and list membership.
  name: SleekFlow Lists API
  slug: sleekflow-lists-api
- baseURL: https://api.sleekflow.io
  baseurl_source: declared
  description: Send messages, files, and internal notes; check conversation windows.
  name: SleekFlow Messaging API
  slug: sleekflow-messaging-api
- baseURL: https://api.sleekflow.io
  baseurl_source: declared
  description: Manage staff and teams.
  name: SleekFlow Staff and Teams API
  slug: sleekflow-staff-and-teams-api
- baseURL: https://api.sleekflow.io
  baseurl_source: declared
  description: Register webhook subscriptions for platform events.
  name: SleekFlow Webhooks API
  slug: sleekflow-webhooks-api
artifact_total: 46
collections:
- collection_type: open
  name: SleekFlow Platform Companies API
  slug: open-sleekflow-companies-api
- collection_type: open
  name: SleekFlow Platform Companies Contacts API
  slug: open-sleekflow-contacts-api
- collection_type: open
  name: SleekFlow Platform Companies Conversations API
  slug: open-sleekflow-conversations-api
- collection_type: open
  name: SleekFlow Platform Companies Lists API
  slug: open-sleekflow-lists-api
- collection_type: open
  name: SleekFlow Platform Companies Messaging API
  slug: open-sleekflow-messaging-api
- collection_type: open
  name: SleekFlow Platform Companies Staff and Teams API
  slug: open-sleekflow-staff-and-teams-api
- collection_type: open
  name: SleekFlow Platform Companies Webhooks API
  slug: open-sleekflow-webhooks-api
- collection_type: open
  name: SleekFlow Platform API
  slug: open-sleekflow
common:
- group: design
  href: https://artifacts.apis.io/sleekflow/rules/sleekflow-rules.yml
  title: ''
  type: Spectral
  url: rules/sleekflow-rules.yml
- group: design
  href: https://artifacts.apis.io/sleekflow/json-ld/sleekflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sleekflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/sleekflow/vocabulary/sleekflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sleekflow-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sleekflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sleekflow/data-model/sleekflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sleekflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/sleekflow/errors/sleekflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sleekflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sleekflow/conformance/sleekflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sleekflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sleekflow/llms/sleekflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sleekflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/sleekflow/well-known/sleekflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sleekflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/sleekflow/hosts/sleekflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sleekflow-hosts.yml
- group: build
  href: https://artifacts.apis.io/sleekflow/integrations/sleekflow-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sleekflow-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sleekflow/vendors/sleekflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sleekflow-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://sleekflow.io/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sleekflow.io/terms
- group: operate
  title: ''
  type: Support
  url: https://help.sleekflow.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.sleekflow.io/en_US
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sleekflow.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://sleekflow.io/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://feedback.sleekflow.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sleekflow.io/getting-started/start-exploring
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SleekFlow
- group: commercial
  title: ''
  type: Pricing
  url: https://sleekflow.io/whatsapp-pricing-calculator
- group: other
  href: https://artifacts.apis.io/sleekflow/capabilities/sleekflow-capability-edges.yml
  title: SleekFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/sleekflow-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sleekflow/agentic-access/sleekflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sleekflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sleekflow/security/sleekflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleekflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sleekflow/authentication/sleekflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sleekflow-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sleekflow
- group: company
  title: ''
  type: Website
  url: https://sleekflow.io
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.sleekflow.io/docs/platform-api/nijbjgxrs4s50-sleek-flow-platform-api
- group: commercial
  href: https://artifacts.apis.io/sleekflow/plans/sleekflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sleekflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sleekflow/rate-limits/sleekflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sleekflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sleekflow/finops/sleekflow-finops.yml
  title: ''
  type: FinOps
  url: finops/sleekflow-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://sleekflow.io/blog
coverage:
  checked: '2026-12-11'
  detail: Provider's documentation site could not be fetched or rendered, preventing discovery of any contract.
  evidence:
  - status: error
    url: https://docs.sleekflow.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-20'
description: SleekFlow is an omnichannel social-commerce and customer-engagement platform that unifies WhatsApp, Facebook Messenger, Instagram, WeChat, LINE, SMS, and live chat into a single inbox with automation, broadcast, and AI. The SleekFlow Platform API exposes contacts, conversations, messaging, companies, lists, staff and teams, and webhooks for building custom integrations on top of the platform.
finops:
- has_sources: true
  method: generated
  name: SleekFlow Finops
  primary_unit: ''
  service_category: Business Application Services
  slug: sleekflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sleekflow.png
json_schemas:
- name: AssigneeUpdate
  property_count: 2
  slug: sleekflow-assignee-update
- name: CompanyInput
  property_count: 3
  slug: sleekflow-company-input
- name: Company
  property_count: 4
  slug: sleekflow-company
- name: ContactGroupInput
  property_count: 1
  slug: sleekflow-contact-group-input
- name: ContactGroup
  property_count: 4
  slug: sleekflow-contact-group
- name: ContactIdList
  property_count: 1
  slug: sleekflow-contact-id-list
- name: ContactInput
  property_count: 5
  slug: sleekflow-contact-input
- name: ContactList
  property_count: 4
  slug: sleekflow-contact-list
- name: Contact
  property_count: 8
  slug: sleekflow-contact
- name: ContactSearchRequest
  property_count: 4
  slug: sleekflow-contact-search-request
- name: Conversation
  property_count: 7
  slug: sleekflow-conversation
- name: ConversationWindow
  property_count: 3
  slug: sleekflow-conversation-window
- name: Message
  property_count: 8
  slug: sleekflow-message
- name: SendMessageRequest
  property_count: 4
  slug: sleekflow-send-message-request
- name: Staff
  property_count: 5
  slug: sleekflow-staff
- name: TeamInput
  property_count: 1
  slug: sleekflow-team-input
- name: Team
  property_count: 3
  slug: sleekflow-team
- name: WebhookInput
  property_count: 2
  slug: sleekflow-webhook-input
- name: Webhook
  property_count: 4
  slug: sleekflow-webhook
jsonld:
- class_count: 19
  name: Sleekflow Context
  property_count: 35
  slug: sleekflow-context
layout: provider
modified: '2026-06-20'
name: SleekFlow
nav: Providers
network: true
overview: 'SleekFlow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Companies API, Contacts API, Conversations API, and 4 more. Tagged areas include Messaging, Omnichannel, WhatsApp, Customer Engagement, and Social Commerce.


  The SleekFlow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SleekFlow''s developer surface includes support, changelog, getting-started guide, pricing, authentication, documentation, engineering blog, and 26 more developer resources.'
plans:
- name: SleekFlow Plans Pricing
  plan_count: 6
  slug: sleekflow-plans-pricing
- name: SleekFlow Price Estimates
  plan_count: 0
  slug: sleekflow-price-estimates
random_paper: 12
rate_limits:
- limit_count: 1
  name: SleekFlow Rate Limits
  slug: sleekflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SleekFlow API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 2
  slug: sleekflow-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.8
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/sleekflow/sleekflow-2026-06-20T194028.png
security:
- kind: authentication
  name: SleekFlow Authentication
  slug: sleekflow-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SleekFlow Domain Security
  slug: sleekflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: sleekflow-create-and-get-company
  slug: sleekflow-create-and-get-company
  url: https://artifacts.apis.io/sleekflow/skills/sleekflow-create-and-get-company.md
- name: sleekflow-create-list-and-add-contacts
  slug: sleekflow-create-list-and-add-contacts
  url: https://artifacts.apis.io/sleekflow/skills/sleekflow-create-list-and-add-contacts.md
- name: sleekflow-webhook-registration
  slug: sleekflow-webhook-registration
  url: https://artifacts.apis.io/sleekflow/skills/sleekflow-webhook-registration.md
slug: sleekflow
tags:
- Messaging
- Omnichannel
- WhatsApp
- Customer Engagement
- Social Commerce
- Automation
website: https://sleekflow.io
---
