---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Updox Agentic Access
  operation_count: 10
  slug: updox-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- description: Send and receive HISP Direct secure messages between providers, with Direct Messaging webhooks for delivery/receipt events. Endpoints modeled from Updox's documented Direct Messaging functional area a
  name: Updox Direct Messaging API
  slug: updox-direct-messaging-api
- description: Manage secure two-way patient conversations (secure text/SMS threads), with Secure Conversation Management webhooks for new-message events. Endpoints modeled from Updox's documented functional area an
  name: Updox Secure Conversation API
  slug: updox-secure-conversation-api
- description: Create, retrieve, and route documents within the Updox inbox, with Document Management webhooks for document lifecycle events. Endpoints modeled from Updox's documented functional area and webhook cat
  name: Updox Document Management API
  slug: updox-document-management-api
- description: Create and update patient records and demographics that anchor reminders, forms, portal access, and conversations, with Patient Management webhooks. Endpoints modeled from Updox's documented functiona
  name: Updox Patient Management API
  slug: updox-patient-management-api
- description: Provision and manage patient portal access and portal messaging, with Patient Portal webhooks for portal activity. Endpoints modeled from Updox's documented functional area and webhook catalog.
  name: Updox Patient Portal API
  slug: updox-patient-portal-api
- description: Schedule and manage appointment reminders and broadcast messages across text, voice, and email, with Reminders webhooks for confirmation/response events. Endpoints modeled from Updox's documented func
  name: Updox Reminders API
  slug: updox-reminders-api
- description: Send electronic intake and consent forms to patients and receive completed submissions, with Forms webhooks for completion events. Endpoints modeled from Updox's documented functional area and webhook
  name: Updox Forms API
  slug: updox-forms-api
- description: Administer accounts, users, and application connectivity, including the tiered Ping health-check actions (Ping, PingWithApplicationAuth, PingWithAccountAuth, PingWithAuth) and Account Management webho
  name: Updox Account Management API
  slug: updox-account-management-api
- baseURL: https://updoxqa.com/api/io
  baseurl_source: declared
  description: Practice-level contact/address-book actions.
  name: Updox Address Book API
  slug: updox-address-book-api
- baseURL: https://updoxqa.com/api/io
  baseurl_source: declared
  description: Inbound electronic fax retrieval.
  name: Updox Faxing API
  slug: updox-faxing-api
- baseURL: https://updoxqa.com/api/io
  baseurl_source: declared
  description: Connectivity and authentication health checks.
  name: Updox Ping API
  slug: updox-ping-api
- baseURL: https://updoxqa.com/api/io
  baseurl_source: declared
  description: Telehealth video call actions.
  name: Updox Video Chat API
  slug: updox-video-chat-api
artifact_total: 22
collections:
- collection_type: open
  name: Updox IO API (Modeled) Address Book API
  slug: open-updox-address-book-api
- collection_type: open
  name: Updox IO API (Modeled) Address Book Faxing API
  slug: open-updox-faxing-api
- collection_type: open
  name: Updox IO API (Modeled) Address Book Ping API
  slug: open-updox-ping-api
- collection_type: open
  name: Updox IO API (Modeled) Address Book Video Chat API
  slug: open-updox-video-chat-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.updox.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.updox.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/updox/agentic-access/updox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/updox-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/updox/security/updox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/updox-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/updox
- group: company
  title: ''
  type: Website
  url: https://www.updox.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.updox.com/help/public-api
- group: docs
  title: ''
  type: APIReference
  url: https://updoxqa.com/api/newio
- group: operate
  title: ''
  type: Support
  url: https://www.updox.com/support/
- group: commercial
  href: https://artifacts.apis.io/updox/plans/updox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/updox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/updox/rate-limits/updox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/updox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/updox/finops/updox-finops.yml
  title: ''
  type: FinOps
  url: finops/updox-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.updox.com
created: '2026-07-04'
description: Updox is a healthcare communication and patient engagement platform for in-person and virtual care, offering a single inbox for secure/direct messaging, electronic fax, document management, patient reminders, forms, and telehealth video chat, integrated with 100+ EHR and pharmacy management systems. Updox has been a part of EverCommerce (NASDAQ - EVCM) since its December 2020 acquisition. Updox exposes a documented public/partner API (an IO Docs explorer plus a knowledge-base API reference) used mainly by EHR, pharmacy, and integration partners; API access is granted via application credentials rather than open self-serve signup, and much of the endpoint surface below is modeled from Updox's documented functional areas and webhook catalog.
finops:
- has_sources: true
  method: generated
  name: Updox Finops
  primary_unit: ''
  service_category: Healthcare Communication and Patient Engagement
  slug: updox-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/updox.png
layout: provider
modified: '2026-10-06'
name: Updox
nav: Providers
network: true
overview: 'Updox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Address Book API, Faxing API, Ping API, and 9 more. Tagged areas include Healthcare, Patient Engagement, Secure Messaging, Electronic Fax, and Telehealth.


  The Updox catalog on APIs.io includes 1 Spectral governance ruleset.


  Updox''s developer surface includes engineering blog, documentation, API reference, support, and 9 more developer resources.'
plans:
- name: Updox Plans Pricing
  plan_count: 4
  slug: updox-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Updox Rate Limits
  slug: updox-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Updox API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: updox-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.0
    developer_ergonomics: 22.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/updox/updox-2026-09-02T165022.png
security:
- kind: domain-security
  name: Updox Domain Security
  slug: updox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: updox
tags:
- Healthcare
- Patient Engagement
- Secure Messaging
- Electronic Fax
- Telehealth
- Document Management
- HIPAA
- Ever Commerce
website: https://www.updox.com
---
