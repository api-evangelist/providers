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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Mailfornet Agentic Access
  operation_count: 12
  slug: mailfornet-com-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.mailfornet.com/v1
  baseurl_source: declared
  description: The Account API from Mailfornet — 2 operation(s) for account.
  name: Mailfornet Account API
  slug: mailfornet-com-account-api
- baseURL: https://api.mailfornet.com/v1
  baseurl_source: declared
  description: The Inboxes API from Mailfornet — 2 operation(s) for inboxes.
  name: Mailfornet Inboxes API
  slug: mailfornet-com-inboxes-api
- baseURL: https://api.mailfornet.com/v1
  baseurl_source: declared
  description: The Messages API from Mailfornet — 3 operation(s) for messages.
  name: Mailfornet Messages API
  slug: mailfornet-com-messages-api
- baseURL: https://api.mailfornet.com/v1
  baseurl_source: declared
  description: The Webhooks API from Mailfornet — 4 operation(s) for webhooks.
  name: Mailfornet Webhooks API
  slug: mailfornet-com-webhooks-api
artifact_total: 17
asyncapis:
- description: ''
  name: Mailfornet Com Webhooks
  slug: mailfornet-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/mailfornet-com/capabilities/mailfornet-com-capability-edges.yml
  title: Mailfornet Business Capability Map
  type: CapabilityMap
  url: capabilities/mailfornet-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailfornet-com/agentic-access/mailfornet-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailfornet-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mailfornet-com/plans/mailfornet-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailfornet-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailfornet-com/rules/mailfornet-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailfornet-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailfornet-com/json-ld/mailfornet-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailfornet-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailfornet-com/vocabulary/mailfornet-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailfornet-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailfornet-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailfornet-com/asyncapi/mailfornet-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailfornet-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailfornet-com/data-model/mailfornet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailfornet-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mailfornet-com/changelog/mailfornet-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mailfornet-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/mailfornet-com/conventions/mailfornet-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mailfornet-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailfornet-com/conventions/mailfornet-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailfornet-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailfornet-com/authentication/mailfornet-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailfornet-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/mailfornet-com/errors/mailfornet-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailfornet-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailfornet-com/conformance/mailfornet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailfornet-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailfornet-com/llms/mailfornet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailfornet-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mailfornet-com/hosts/mailfornet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailfornet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailfornet-com/vendors/mailfornet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailfornet-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/mailfornet-com/packages/mailfornet-com-packages.yml
  title: ''
  type: SDKs
  url: packages/mailfornet-com-packages.yml
- group: build
  href: https://artifacts.apis.io/mailfornet-com/packages/mailfornet-com-packages.yml
  title: ''
  type: Packages
  url: packages/mailfornet-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://mailfornet.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://mailfornet.com/developers/changelog
- group: auth
  href: https://artifacts.apis.io/mailfornet-com/security/mailfornet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailfornet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailfornet.com/
- group: other
  title: ''
  type: Description
  url: https://mailfornet.com/
- group: other
  title: ''
  type: Tags
  url: https://mailfornet.com/
- group: other
  title: ''
  type: Image
  url: https://mailfornet.com/favicon.ico
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mailfornet.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mailfornet.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://mailfornet.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://mailfornet.com/developers/quickstart
- group: operate
  title: ''
  type: Support
  url: https://mailfornet.com/contact
- group: company
  title: ''
  type: Blog
  url: https://mailfornet.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mailfornet.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailfornet.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailfornet.com/privacy
created: '2026-11-17'
description: Mailfornet provides a free temporary email service that creates disposable, receive‑only inboxes in one click without requiring sign‑up. Users can obtain a random address, receive verification codes or sign‑up emails, and the address and its messages are deleted when replaced or when its timer expires. Paid plans offer permanent addresses, custom usernames, and multiple simultaneous inboxes.
image: https://mailfornet.com/assets/img/og-image.png
json_schemas:
- name: Inbox
  property_count: 3
  slug: mailfornet-com-inbox
- name: Message
  property_count: 12
  slug: mailfornet-com-message
- name: MessageSummary
  property_count: 5
  slug: mailfornet-com-message-summary
- name: VerificationCode
  property_count: 7
  slug: mailfornet-com-verification-code
- name: Webhook
  property_count: 5
  slug: mailfornet-com-webhook
jsonld:
- class_count: 6
  name: Mailfornet Com Context
  property_count: 18
  slug: mailfornet-com-context
layout: provider
modified: '2026-11-17'
name: Mailfornet
nav: Providers
network: true
overview: 'Mailfornet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Inboxes API, Messages API, and 1 more. Tagged areas include Temporary Email, Disposable Email, Email Verification, Privacy, and Developer API.


  The Mailfornet catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Mailfornet''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: Mailfornet Plans Pricing
  plan_count: 2
  slug: mailfornet-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Mailfornet API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 1
  slug: mailfornet-com-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailfornet-com/mailfornet-com-2026-12-08T225801.png
security:
- kind: authentication
  name: Mailfornet Authentication
  slug: mailfornet-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mailfornet Domain Security
  slug: mailfornet-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: mailfornet-com-inbox-create-delete
  slug: mailfornet-com-inbox-create-delete
  url: https://artifacts.apis.io/mailfornet-com/skills/mailfornet-com-inbox-create-delete.md
slug: mailfornet-com
tags:
- Temporary Email
- Disposable Email
- Email Verification
- Privacy
- Developer API
website: https://mailfornet.com/
---
