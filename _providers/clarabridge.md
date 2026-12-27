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
artifact_total: 1
common:
- group: company
  title: Clarabridge (redirects to Qualtrics)
  type: Website
  url: https://www.clarabridge.com/
- group: docs
  title: Clarabridge on Qualtrics
  type: Documentation
  url: https://www.qualtrics.com/clarabridge/
- group: auth
  href: https://artifacts.apis.io/clarabridge/security/clarabridge-domain-security.yml
  title: Domain security posture (probed)
  type: DomainSecurity
  url: security/clarabridge-domain-security.yml
created: '2026-07-17'
description: 'Clarabridge was a customer experience management (CEM) and conversational analytics company known for its natural-language-understanding platform that analyzed unstructured customer feedback — contact-center transcripts, chat, email, surveys, social media, and online reviews — to surface sentiment, emotion, effort, intent, and emerging topics. Qualtrics acquired Clarabridge in 2021, and the technology has since been integrated and rebranded inside the Qualtrics XM platform: Clarabridge Studio became Qualtrics XM Discover and Clarabridge Engage became Qualtrics Connect. Clarabridge no longer operates an independent developer portal or public API; its capabilities are now delivered through Qualtrics. This profile is retained as a company/brand record in the API Evangelist network with an acquisition pointer to Qualtrics.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clarabridge.png
layout: provider
modified: '2026-07-18'
name: Clarabridge
nav: Providers
network: true
overview: 'Clarabridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Experience, Conversational Analytics, Text Analytics, and Sentiment Analysis.


  Clarabridge''s developer surface includes documentation and 2 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.75
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clarabridge/clarabridge-2026-07-25T205502.png
security:
- kind: domain-security
  name: Clarabridge Domain Security
  slug: clarabridge-domain-security
  summary_line: DMARC
slug: clarabridge
tags:
- Company
- Customer Experience
- Conversational Analytics
- Text Analytics
- Sentiment Analysis
- Natural Language Understanding
- Voice of the Customer
- Acquired
website: https://www.clarabridge.com/
---
