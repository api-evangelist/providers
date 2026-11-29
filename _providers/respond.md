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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Respond.io Agentic Access
  operation_count: 20
  slug: respond-agentic-access
  summary_line: 20 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Internal collaboration comments on a contact.
  name: Respond.io Comments API
  slug: respond-comments-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Create, read, update, merge, list, and delete contacts.
  name: Respond.io Contacts API
  slug: respond-contacts-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Open, close, status, and assign conversations.
  name: Respond.io Conversations API
  slug: respond-conversations-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Structured contact metadata definitions.
  name: Respond.io Custom Fields API
  slug: respond-custom-fields-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Send messages to contacts and read message history.
  name: Respond.io Messages API
  slug: respond-messages-api
- baseURL: https://api.respond.io/v2
  baseurl_source: declared
  description: Workspace tags and contact tag assignment.
  name: Respond.io Tags API
  slug: respond-tags-api
artifact_total: 21
collections:
- collection_type: open
  name: Respond.io Developer Comments API
  slug: open-respond-comments-api
- collection_type: open
  name: Respond.io Developer Comments Contacts API
  slug: open-respond-contacts-api
- collection_type: open
  name: Respond.io Developer Comments Conversations API
  slug: open-respond-conversations-api
- collection_type: open
  name: Respond.io Developer Comments Custom Fields API
  slug: open-respond-custom-fields-api
- collection_type: open
  name: Respond.io Developer Comments Messages API
  slug: open-respond-messages-api
- collection_type: open
  name: Respond.io Developer Comments Tags API
  slug: open-respond-tags-api
- collection_type: open
  name: Respond.io Developer API
  slug: open-respond
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://respond.io/pricing
- group: other
  href: https://artifacts.apis.io/respond/capabilities/respond-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/respond-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/respond/agentic-access/respond-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/respond-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/respond/security/respond-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/respond-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/respond/security/respond-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/respond-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/respond/authentication/respond-authentication.yml
  title: ''
  type: Authentication
  url: authentication/respond-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/respond-io
- group: company
  title: ''
  type: Website
  url: https://respond.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.respond.io/
- group: commercial
  href: https://artifacts.apis.io/respond/plans/respond-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/respond-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/respond/rate-limits/respond-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/respond-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/respond/finops/respond-finops.yml
  title: ''
  type: FinOps
  url: finops/respond-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://respond.io/blog/rss.xml
created: '2026-06-20'
description: Respond.io is an AI-powered customer-conversation management platform that unifies omnichannel messaging - WhatsApp, Messenger, Instagram, Telegram, SMS, email, and website chat - into a single inbox. Its REST Developer API lets businesses manage contacts, send and read messages across channels, manage conversations, post comments, apply tags and custom fields, and subscribe to webhooks.
finops:
- has_sources: true
  method: derived
  name: Respond.io Finops
  primary_unit: subscription
  service_category: ''
  slug: respond-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/respond.png
layout: provider
modified: '2026-06-20'
name: Respond.io
nav: Providers
network: true
overview: 'Respond.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Comments API, Contacts API, Conversations API, and 3 more. Tagged areas include Messaging, Omnichannel, Customer Conversations, WhatsApp, and Artificial Intelligence.


  The Respond.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Respond.io''s developer surface includes pricing, authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Respond.io Plans Pricing
  plan_count: 4
  slug: respond-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Respond.io Rate Limits
  slug: respond-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Respond.io API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: respond-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 46.8
    contract_governance: 13.6
    contract_quality: 59.9
    developer_ergonomics: 32.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/respond/respond-2026-06-20T192954.png
security:
- kind: authentication
  name: Respond.io Authentication
  slug: respond-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Respond.io Domain Security
  slug: respond-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Respond.io Trust Center
  slug: respond-trust-center
  summary_line: ISO 27001, GDPR
slug: respond
tags:
- Messaging
- Omnichannel
- Customer Conversations
- WhatsApp
- Artificial Intelligence
website: https://respond.io/
---
