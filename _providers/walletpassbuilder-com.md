---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: WalletPassBuilder Agentic Access
  operation_count: 18
  slug: walletpassbuilder-com-agentic-access
  summary_line: 18 operations · 8 acting
api_count: 1
apis:
- baseURL: https://walletpassbuilder.com/api/v1
  baseurl_source: declared
  description: The Activity API from WalletPassBuilder, for activity.
  name: WalletPassBuilder Activity API
  slug: walletpassbuilder-com-activity-api
- baseURL: https://walletpassbuilder.com/api/v1
  baseurl_source: declared
  description: The Credits API from WalletPassBuilder, for credits.
  name: WalletPassBuilder Credits API
  slug: walletpassbuilder-com-credits-api
- baseURL: https://walletpassbuilder.com/api/v1
  baseurl_source: declared
  description: The Events API from WalletPassBuilder, for events.
  name: WalletPassBuilder Events API
  slug: walletpassbuilder-com-events-api
- baseURL: https://walletpassbuilder.com/api/v1
  baseurl_source: declared
  description: The Loyalty API from WalletPassBuilder, for loyalty.
  name: WalletPassBuilder Loyalty API
  slug: walletpassbuilder-com-loyalty-api
- baseURL: https://walletpassbuilder.com/api/v1
  baseurl_source: declared
  description: The Me API from WalletPassBuilder, for me.
  name: WalletPassBuilder Me API
  slug: walletpassbuilder-com-me-api
- baseURL: https://walletpassbuilder.com/api/v1
  baseurl_source: declared
  description: The Notifications API from WalletPassBuilder, for notifications.
  name: WalletPassBuilder Notifications API
  slug: walletpassbuilder-com-notifications-api
- baseURL: https://walletpassbuilder.com/api/v1
  baseurl_source: declared
  description: The Passes API from WalletPassBuilder, for passes.
  name: WalletPassBuilder Passes API
  slug: walletpassbuilder-com-passes-api
- baseURL: https://walletpassbuilder.com/api/v1
  baseurl_source: declared
  description: The Places API from WalletPassBuilder, for places.
  name: WalletPassBuilder Places API
  slug: walletpassbuilder-com-places-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/walletpassbuilder-com/capabilities/walletpassbuilder-com-capability-edges.yml
  title: WalletPassBuilder Business Capability Map
  type: CapabilityMap
  url: capabilities/walletpassbuilder-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/walletpassbuilder-com/agentic-access/walletpassbuilder-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/walletpassbuilder-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/walletpassbuilder-com/plans/walletpassbuilder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walletpassbuilder-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/walletpassbuilder-com/rules/walletpassbuilder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/walletpassbuilder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/walletpassbuilder-com/json-ld/walletpassbuilder-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/walletpassbuilder-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/walletpassbuilder-com/vocabulary/walletpassbuilder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/walletpassbuilder-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/walletpassbuilder-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/walletpassbuilder-com/data-model/walletpassbuilder-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/walletpassbuilder-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/walletpassbuilder-com/errors/walletpassbuilder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/walletpassbuilder-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/walletpassbuilder-com/conformance/walletpassbuilder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/walletpassbuilder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/walletpassbuilder-com/llms/walletpassbuilder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/walletpassbuilder-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/walletpassbuilder-com/well-known/walletpassbuilder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/walletpassbuilder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/walletpassbuilder-com/hosts/walletpassbuilder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/walletpassbuilder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/walletpassbuilder-com/vendors/walletpassbuilder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/walletpassbuilder-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://walletpassbuilder.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/walletpassbuilder
- group: auth
  href: https://artifacts.apis.io/walletpassbuilder-com/authentication/walletpassbuilder-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/walletpassbuilder-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/walletpassbuilder-com/security/walletpassbuilder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walletpassbuilder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://walletpassbuilder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://walletpassbuilder.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://walletpassbuilder.com/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://walletpassbuilder.com/start
- group: commercial
  title: ''
  type: Pricing
  url: https://walletpassbuilder.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://walletpassbuilder.com/help/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://walletpassbuilder.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://walletpassbuilder.com/terms
created: '2026-11-28'
description: WalletPassBuilder provides a platform to create, customize, and manage digital passes for Apple Wallet and Google Wallet. Businesses can build loyalty cards, membership cards, event tickets, coupons, and more without developing their own app. The service offers a live editor, real‑time updates, notifications, and integrations with tools like Stripe, Shopify, and Zapier. It includes a REST API for programmatic pass creation, webhook automation, and analytics, supporting data residency in the US or EU and compliance with GDPR and CCPA.
image: https://walletpassbuilder.com/_next/static/media/share-card.14_chj7r2j-fc.png
json_schemas:
- name: Notification
  property_count: 13
  slug: walletpassbuilder-com-notification
- name: NotificationSendResult
  property_count: 6
  slug: walletpassbuilder-com-notification-send-result
- name: PassListItem
  property_count: 8
  slug: walletpassbuilder-com-pass-list-item
- name: PassTemplate
  property_count: 10
  slug: walletpassbuilder-com-pass-template
- name: PublishedPass
  property_count: 3
  slug: walletpassbuilder-com-published-pass
- name: Recipient
  property_count: 5
  slug: walletpassbuilder-com-recipient
jsonld:
- class_count: 18
  name: Walletpassbuilder Com Context
  property_count: 67
  slug: walletpassbuilder-com-context
layout: provider
modified: '2026-11-28'
name: WalletPassBuilder
nav: Providers
network: true
overview: 'WalletPassBuilder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activity API, Credits API, Events API, and 5 more. Tagged areas include Wallet Passes, Loyalty, Membership, Coupons, and Gift Cards.


  The WalletPassBuilder catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WalletPassBuilder''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 20 more developer resources.'
plans:
- name: WalletPassBuilder Plans Pricing
  plan_count: 1
  slug: walletpassbuilder-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: WalletPassBuilder API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: walletpassbuilder-com-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 49.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: WalletPassBuilder Authentication
  slug: walletpassbuilder-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WalletPassBuilder Domain Security
  slug: walletpassbuilder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: walletpassbuilder-com-create-pass-with-recipient-and-notify
  slug: walletpassbuilder-com-create-pass-with-recipient-and-notify
  url: https://artifacts.apis.io/walletpassbuilder-com/skills/walletpassbuilder-com-create-pass-with-recipient-and-notify.md
slug: walletpassbuilder-com
tags:
- Wallet Passes
- Loyalty
- Membership
- Coupons
- Gift Cards
- Event Tickets
- Digital Cards
website: https://walletpassbuilder.com/
---
