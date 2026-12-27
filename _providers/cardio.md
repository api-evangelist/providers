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
- group: other
  title: PayPal
  type: ParentCompany
  url: https://apis.io/providers/paypal/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/card-io/card.io-iOS-SDK/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/card-io/card.io-iOS-SDK/releases
- group: company
  title: ''
  type: Website
  url: https://www.card.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/card-io
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/card-io/card.io-iOS-SDK/blob/master/README.md
- group: build
  title: card.io iOS SDK (archived)
  type: SourceCode
  url: https://github.com/card-io/card.io-iOS-SDK
- group: build
  title: card.io Android SDK (archived)
  type: SourceCode
  url: https://github.com/card-io/card.io-Android-SDK
- group: build
  href: https://artifacts.apis.io/cardio/packages/cardio-packages.yml
  title: ''
  type: Packages
  url: packages/cardio-packages.yml
- group: build
  href: https://artifacts.apis.io/cardio/packages/cardio-packages.yml
  title: ''
  type: SDKs
  url: packages/cardio-packages.yml
- group: auth
  href: https://artifacts.apis.io/cardio/security/cardio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cardio/llms/cardio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardio-llms.txt
created: '2026-07-17'
description: card.io was a mobile SDK company that provided fast, easy credit-card scanning inside iOS and Android apps using the device camera, letting users capture card details by holding a card up to the lens instead of typing them. Founded around 2011 and backed by Uncork Capital (then SoftTech VC), card.io was acquired by PayPal in 2012. Its scanning SDKs for iOS, Android, Cordova, and React Native were open-sourced in December 2014 under the card-io GitHub organization, and the product was ultimately discontinued. The company operated no public REST or web API; its product surface was a set of client-side mobile SDKs, all of which are now archived. This profile is maintained for network completeness and historical/portfolio context.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cardio.png
layout: provider
modified: '2026-07-18'
name: card.io
nav: Providers
network: true
overview: 'card.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Mobile, SDK, and Credit Cards.


  card.io''s developer surface includes documentation and 11 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 0.0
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardio/cardio-2026-07-25T204718.png
security:
- kind: domain-security
  name: card.io Domain Security
  slug: cardio-domain-security
  summary_line: DMARC
slug: cardio
tags:
- Company
- Payments
- Mobile
- SDK
- Credit Cards
- Computer Vision
- Card Scanning
- Defunct
website: https://www.card.io
---
