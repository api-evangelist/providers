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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.letgo.com/blog/
- group: agent
  href: https://artifacts.apis.io/letgo/llms/letgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/letgo-llms.txt
- group: auth
  href: https://artifacts.apis.io/letgo/security/letgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/letgo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.letgo.com/
created: '2026-07-17'
description: letgo is a mobile-first classifieds and secondhand marketplace where individuals list, browse, and negotiate on used goods — vehicles, electronics, furniture, and household items — with chat-based buyer/seller messaging and location-based discovery. Launched in 2015 and backed by Naspers/OLX, letgo grew into one of the largest peer-to-peer resale apps in the United States before combining its US operation with OfferUp in 2020. The letgo brand and letgo.com continue to operate as a regional classifieds marketplace; the live site currently serves a Turkish-language catalog (category browsing, search, and an otoplus vehicles section per its robots.txt). letgo publishes no public developer program, API documentation, or SDKs. The application-internal API under /api/ is explicitly disallowed in robots.txt, and the entire site sits behind an Akamai bot-mitigation challenge, so no developer surface could be verified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/letgo.png
layout: provider
modified: '2026-10-06'
name: LetGo
nav: Providers
network: true
overview: 'LetGo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Classifieds, Marketplace, Secondhand, and Peer to Peer Commerce.


  LetGo''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.1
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
screenshot: https://apis.io/screenshots/letgo/letgo-2026-10-11T190929.png
security:
- kind: domain-security
  name: LetGo Domain Security
  slug: letgo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: letgo
tags:
- Company
- Classifieds
- Marketplace
- Secondhand
- Peer to Peer Commerce
- Mobile Commerce
- Consumer
website: https://www.letgo.com/
---
