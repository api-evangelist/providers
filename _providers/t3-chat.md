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
    markdown_negotiation: na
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://t3.chat/security-policy
- group: auth
  href: https://artifacts.apis.io/t3-chat/well-known/t3-chat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/t3-chat-security.txt
- group: agent
  href: https://artifacts.apis.io/t3-chat/well-known/t3-chat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/t3-chat-well-known.yml
- group: other
  href: https://artifacts.apis.io/t3-chat/hosts/t3-chat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/t3-chat-hosts.yml
- group: other
  href: https://artifacts.apis.io/t3-chat/vendors/t3-chat-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/t3-chat-vendors.yml
- group: auth
  href: https://artifacts.apis.io/t3-chat/security/t3-chat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/t3-chat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/t3-chat/security/t3-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/t3-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://t3.chat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://t3.chat/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://t3.chat/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://t3.chat/faq
coverage:
  checked: '2026-12-24'
  detail: T3 Chat's own llms.txt at t3.chat/llms.txt says verbatim "We don't have an API.", its sitemap lists only the app, status, FAQ and legal pages, and the only documented programmatic entry point is a browser deep link (/new?q=) described in the FAQ.
  evidence:
  - status: 200
    url: https://t3.chat/llms.txt
  - status: 200
    url: https://t3.chat/sitemap.xml
  - status: 200
    url: https://t3.chat/faq
  - status: 404
    url: https://t3.chat/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: T3 Chat is a consumer AI chat application operated by T3 Tools, Inc. (San Francisco) that lets subscribers chat with many large language models from different providers (OpenAI, Anthropic, Google and models routed through OpenRouter) in one interface, with web search, attachments, profiles and bring-your-own-key support. T3 Chat states in its own llms.txt that it does not have an API; the only documented programmatic entry point is a browser deep link (/new?q=...) for starting a new chat with a chosen model.
image: https://s40vlb3kca.ufs.sh/f/7v4pu1gTNmoZsyZ4fYXtUbqn3AQHWiPTI2GYSfl71vd6trxk.jpg
layout: provider
modified: '2026-12-24'
name: T3 Chat
nav: Providers
network: true
overview: 'T3 Chat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Chat, LLM, and Consumer.


  T3 Chat''s developer surface includes support and 10 more developer resources.'
plans:
- name: T3 Chat Plans Pricing
  plan_count: 0
  slug: t3-chat-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 11.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.25
  coverage:
    artifact_dirs: 8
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
    discoverability: 58.9
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: T3 Chat Domain Security
  slug: t3-chat-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: T3 Chat Vulnerability Disclosure
  slug: t3-chat-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: t3-chat
tags:
- Company
- Artificial Intelligence
- Chat
- LLM
- Consumer
- Y Combinator
website: https://t3.chat
---
