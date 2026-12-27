---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/textai/hosts/textai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/textai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/textai/security/textai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.text.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.text.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.text.ai/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.text.ai/contactus
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.text.ai/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.text.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: Text.ai only ever shipped the consumer group-chat app Alfi (now sunsetting per its homepage); www.text.ai links no docs, API reference, SDK or developer page, its sitemap lists only marketing and legal pages, and api.text.ai, docs.text.ai and developers.text.ai do not resolve.
  evidence:
  - status: 200
    url: https://www.text.ai/
  - status: 200
    url: https://www.text.ai/sitemap.xml
  - status: 404
    url: https://www.text.ai/llms.txt
  - status: 0
    url: https://api.text.ai/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Text.ai (TextAI Corporation, San Francisco) is a Y Combinator and SV Angel backed company that built Alfi, a group messaging app with a built-in social AI that helped friend groups make plans, find restaurants, set reminders, split bills and create images inside their chats, available on iOS, Android, SMS, WhatsApp and Telegram. In December 2026 the site announced that Alfi is sunsetting, with subscriptions canceled and refunded, while the company says its work continues in a new chapter. Text.ai publishes no public API, developer portal or SDK.
image: https://framerusercontent.com/assets/s3n7TBWSwKHWg8iN0JKhT9pq4A.png
layout: provider
modified: '2026-12-24'
name: Text.ai
nav: Providers
network: true
overview: 'Text.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Messaging, Group Chat, and Consumer.


  Text.ai''s developer surface includes support and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Text.ai Domain Security
  slug: textai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: textai
tags:
- Company
- Artificial Intelligence
- Messaging
- Group Chat
- Consumer
- Social
website: https://www.text.ai/
---
