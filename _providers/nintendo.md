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
  href: https://artifacts.apis.io/nintendo/hosts/nintendo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nintendo-hosts.yml
- group: other
  href: https://artifacts.apis.io/nintendo/vendors/nintendo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nintendo-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nintendo.com/
- group: auth
  href: https://artifacts.apis.io/nintendo/security/nintendo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nintendo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nintendo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nintendo.com
- group: operate
  title: ''
  type: Support
  url: https://support.nintendo.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nintendo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nintendo.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/nintendo/terms/nintendo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nintendo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nintendo/privacy/nintendo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nintendo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nintendo/eligibility/nintendo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nintendo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nintendo/ai-preferences/nintendo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nintendo-ai-preferences.yml
coverage:
  checked: '2026-10-13'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.nintendo.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Nintendo Co., Ltd. is a Japanese multinational consumer electronics and video game company headquartered in Kyoto, Japan. It creates and publishes some of the most iconic gaming franchises, including Mario, Zelda, and Pokémon, and manufactures dedicated gaming hardware such as the Nintendo Switch. The company operates a global online presence, offering e‑commerce, developer resources, and support services through its official website and developer portal.
image: https://assets.nintendo.com/image/upload/v1643742733/ncom/global/social-share.jpg
layout: provider
modified: '2026-10-13'
name: Nintendo
nav: Providers
network: true
overview: 'Nintendo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Electronics, Entertainment, and Japan.


  Nintendo''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/nintendo/nintendo-2026-11-03T140225.png
security:
- kind: domain-security
  name: Nintendo Domain Security
  slug: nintendo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nintendo
tags:
- Company
- Gaming
- Electronics
- Entertainment
- Japan
website: https://www.nintendo.com
---
