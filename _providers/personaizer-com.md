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
    agentic_commerce: platform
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
  score: 0.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/personaizer-com/llms/personaizer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/personaizer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/personaizer-com/well-known/personaizer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/personaizer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/personaizer-com/hosts/personaizer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/personaizer-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.personaizer.com/security
- group: start
  title: ''
  type: Login
  url: https://personaizer.com/login
- group: auth
  href: https://artifacts.apis.io/personaizer-com/security/personaizer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/personaizer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://personaizer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://personaizer.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://personaizer.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://personaizer.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://personaizer.com/contact
- group: company
  title: ''
  type: Blog
  url: https://personaizer.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://personaizer.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://personaizer.com/terms
coverage:
  checked: '2026-11-20'
  detail: Developer portal pages are JavaScript‑rendered SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://personaizer.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Personaizer provides AI-powered chatbot and live chat solutions for websites, e‑commerce platforms and messaging channels such as WhatsApp, Instagram and Messenger. The service offers omnichannel engagement, virtual try‑on, analytics and human takeover, helping businesses automate sales and support while integrating with Shopify, WooCommerce, WordPress and other platforms. Operated by Personaizer LLC, a Georgia‑registered company, it aims to deliver personalized conversational experiences across web and social media.
image: https://www.personaizer.com/og-image.jpg
layout: provider
modified: '2026-11-20'
name: Personaizer
nav: Providers
network: true
overview: 'Personaizer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Chatbots, Live Chat, E-Commerce, and Messaging.


  Personaizer''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 18.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Personaizer Domain Security
  slug: personaizer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: personaizer-com
tags:
- Artificial Intelligence
- Chatbots
- Live Chat
- E-Commerce
- Messaging
website: https://personaizer.com/
---
