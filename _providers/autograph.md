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
- group: auth
  href: https://artifacts.apis.io/autograph/security/autograph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autograph-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/autograph/well-known/autograph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autograph-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://autograph.io
- group: company
  title: ''
  type: Blog
  url: https://autograph.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://autograph.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.autograph.io/tos.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terms.autograph.io/privacy.pdf
- group: commercial
  href: https://artifacts.apis.io/autograph/terms/autograph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autograph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autograph/privacy/autograph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autograph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autograph/eligibility/autograph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autograph-eligibility.yml
created: '2026-07-17'
description: Autograph is a fan engagement and digital collectibles platform co-founded by Tom Brady and operated by LFG NFTs Corp. It recognizes and rewards fans by turning their passion for athletes, artists, and celebrities into access, experiences, and exclusive rewards. The platform consolidates fan communities and content into a single app, using web3 and NFT technology to let creators and public figures collaborate directly with their supporters. Autograph is a consumer product with no public developer API program at this time; api.autograph.io serves the app backend and docs.autograph.io is a private GitBook.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autograph.png
layout: provider
modified: '2026-07-18'
name: Autograph
nav: Providers
network: true
overview: 'Autograph is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fan Engagement, Digital Collectibles, NFT, and Web3.


  Autograph''s developer surface includes engineering blog, signup flow, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autograph/autograph-2026-07-25T201823.png
security:
- kind: domain-security
  name: Autograph Domain Security
  slug: autograph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autograph
tags:
- Company
- Fan Engagement
- Digital Collectibles
- NFT
- Web3
- Sports
- Entertainment
- Blockchain
- Consumer
website: https://autograph.io
---
