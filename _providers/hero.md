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
api_count: 1
apis:
- description: Hero.io provides AI‑driven Web3 browsing, crypto search, market insights, and a non‑custodial wallet.
  name: Hero API
  slug: hero-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/hero/rules/hero-rules.yml
  title: ''
  type: Spectral
  url: rules/hero-rules.yml
- group: design
  href: https://artifacts.apis.io/hero/json-ld/hero-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hero-context.jsonld
- group: design
  href: https://artifacts.apis.io/hero/vocabulary/hero-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hero-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hero/data-model/hero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hero-data-model.yml
- group: design
  href: https://artifacts.apis.io/hero/conformance/hero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hero-conformance.yml
- group: other
  href: https://artifacts.apis.io/hero/hosts/hero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hero-hosts.yml
- group: other
  href: https://artifacts.apis.io/hero/vendors/hero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hero-vendors.yml
- group: build
  href: https://artifacts.apis.io/hero/packages/hero-packages.yml
  title: ''
  type: SDKs
  url: packages/hero-packages.yml
- group: build
  href: https://artifacts.apis.io/hero/packages/hero-packages.yml
  title: ''
  type: Packages
  url: packages/hero-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hero.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hero.io/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://hero.io/team
- group: docs
  title: ''
  type: Documentation
  url: https://help.hero.io/
- group: auth
  href: https://artifacts.apis.io/hero/security/hero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hero.io/
coverage:
  checked: '2026-12-03'
  detail: OpenAPI spec at https://api.hero.io/swagger/v1/swagger.json describes Crypto.Api, not Hero.io, so no verifiable contract for Hero.
  evidence:
  - status: 200
    url: https://api.hero.io/swagger/v1/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hero.io is an AI‑driven Web3 browser and platform that provides cryptocurrency‑focused search, market insights, and a non‑custodial wallet. It aggregates blockchain data, social‑media sentiment, and expert AI analysis to help users evaluate influencers, spot scams, and make smarter crypto decisions. The service also offers decentralized domain support, AI‑powered chat trading, and privacy‑first browsing features, aiming to be a comprehensive hub for crypto enthusiasts and investors.
image: https://www.hero.io/logo/192x192.png
jsonld:
- class_count: 107
  name: Hero Context
  property_count: 216
  slug: hero-context
layout: provider
modified: '2026-12-03'
name: Hero.io
nav: Providers
network: true
overview: 'Hero.io publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Artificial Intelligence, Cryptocurrency, and Browser.


  The Hero.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hero.io''s developer surface includes documentation and 14 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Hero.io API Rules
  rule_count: 39
  severity_counts:
    error: 31
    hint: 0
    info: 3
    warn: 5
  slug: hero-rules
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hero/hero-2026-12-08T214441.png
security:
- kind: domain-security
  name: Hero.io Domain Security
  slug: hero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hero
tags:
- Company
- Web3
- Artificial Intelligence
- Cryptocurrency
- Browser
website: https://hero.io/
---
