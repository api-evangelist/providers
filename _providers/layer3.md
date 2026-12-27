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
- group: company
  title: ''
  type: Website
  url: https://layer3.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.layer3.xyz
- group: company
  title: ''
  type: Blog
  url: https://layer3.xyz/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/bzktXw3gEY
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layer3.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.termly.io/document/privacy-policy/a7debbc6-4ea7-44e2-a736-34adeab8e0e4
- group: auth
  href: https://artifacts.apis.io/layer3/security/layer3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layer3-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/layer3/terms/layer3-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/layer3-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/layer3/privacy/layer3-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/layer3-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/layer3/eligibility/layer3-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/layer3-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/layer3/ai-preferences/layer3-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/layer3-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/layer3/data-license/layer3-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/layer3-data-license.yml
created: '2026-07-17'
description: Layer3 is a consumer crypto platform that bills itself as a gateway to the onchain economy, combining a gasless smart wallet with curated protocol "Activations" where users complete onchain tasks to earn CUBE rewards and the L3 token. It spans 40+ chains and 500+ applications, adds trading, staking, competitions, perks, and social features, and offers a Builder product that lets protocols launch incentivized activations, set up a Space, and distribute token rewards. It is backed by Electric Capital. No public developer API, OpenAPI specification, or SDK surface was found during enrichment; the docs at docs.layer3.xyz cover the end-user Platform and no-code Builder products only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/layer3.png
layout: provider
modified: '2026-07-20'
name: Layer3
nav: Providers
network: true
overview: 'Layer3 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Web3, Blockchain, and DeFi.


  Layer3''s developer surface includes documentation, engineering blog, support, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/layer3/layer3-2026-07-25T224658.png
security:
- kind: domain-security
  name: Layer3 Domain Security
  slug: layer3-domain-security
  summary_line: TLSv1.3 · DMARC
slug: layer3
tags:
- Company
- Cryptocurrency
- Web3
- Blockchain
- DeFi
- Rewards
- Onboarding
- Wallets
- Quests
website: https://layer3.xyz/
---
