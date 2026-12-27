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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/satisfi-labs/security/satisfi-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/satisfi-labs-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://satisfilabs.com/compliance
- group: auth
  href: https://artifacts.apis.io/satisfi-labs/security/satisfi-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/satisfi-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://satisfilabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.satisfilabs.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.satisfilabs.com/
- group: company
  title: ''
  type: Blog
  url: https://satisfilabs.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.satisfilabs.com/demo
- group: start
  title: ''
  type: Login
  url: https://signin-authentication.satis.fi/u/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.satisfilabs.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.satisfilabs.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/satisfi-labs/llms/satisfi-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/satisfi-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/satisfi-labs/well-known/satisfi-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/satisfi-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/satisfi-labs/privacy/satisfi-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/satisfi-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/satisfi-labs/compliance/satisfi-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/satisfi-labs-compliance.yml
created: '2026-07-17'
description: Satisfi Labs is an agentic AI platform for the sports, entertainment, and tourism industries, delivering specialized conversational AI agents that are built and tuned by industry experts to sell more tickets, scale guest support, improve the fan and visitor experience, and collect first-party customer data. The platform centers on an AI Agent Engine (content management, response types, enrichments, and generated responses trained on a customer's own website and documents), a Live Agent Engine for human handoff, and a Marketing Engine, with channel deployment across web, SMS, WhatsApp, Facebook Messenger, and email and integrations into ticketing (Ticketmaster, SeatGeek, FEVO, Ventrata, ParkWhiz), commerce (Shopify, WordPress), and automation (Zapier, Salesforce) systems. Clients include MLB, the Tampa Bay Buccaneers, Houston Astros, Atlanta Braves, Orlando Magic, and Georgia Tech Athletics. Satisfi Labs is a Techstars-backed company. This profile is maintained by API Evangelist;
  the company exposes a customer application and help center rather than a documented public developer API.
image: https://satisfilabs.com/
layout: provider
modified: '2026-07-21'
name: Satisfi Labs
nav: Providers
network: true
overview: 'Satisfi Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational AI, AI Agents, Chatbots, and Customer Experience.


  Satisfi Labs'' developer surface includes documentation, support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/satisfi-labs/satisfi-labs-2026-09-02T154433.png
security:
- kind: domain-security
  name: Satisfi Labs Domain Security
  slug: satisfi-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Satisfi Labs Trust Center
  slug: satisfi-labs-trust-center
  summary_line: SOC 2, GDPR
slug: satisfi-labs
tags:
- Company
- Conversational AI
- AI Agents
- Chatbots
- Customer Experience
- Sports
- Entertainment
- Tourism
- Ticketing
- Guest Support
website: https://satisfilabs.com/
---
