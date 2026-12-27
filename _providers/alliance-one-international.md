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
  href: https://artifacts.apis.io/alliance-one-international/security/alliance-one-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alliance-one-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pyxus.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pyxus.com/privacy-policy.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pyxus.com/pyxus-alliance-terms.php
- group: operate
  title: ''
  type: Support
  url: https://www.pyxus.com/contact.php
- group: agent
  href: https://artifacts.apis.io/alliance-one-international/llms/alliance-one-international-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alliance-one-international-llms.txt
- group: commercial
  href: https://artifacts.apis.io/alliance-one-international/terms/alliance-one-international-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alliance-one-international-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alliance-one-international/eligibility/alliance-one-international-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alliance-one-international-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alliance-one-international/ai-preferences/alliance-one-international-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alliance-one-international-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alliance-one-international/data-license/alliance-one-international-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alliance-one-international-data-license.yml
coverage:
  checked: '2026-09-01'
  detail: The Alliance One International brand was retired in 2018 when the company renamed itself Pyxus International, and the domain of record for it, pyxusinternational.com, is now a parked domain that answers every path — including a negative-control path that cannot exist — with a 114-byte JavaScript lander; the successor's live site at www.pyxus.com is a corporate brochure for an agricultural commodity business with no developer section, no API, and clean 404s on every named /.well-known/ path.
  evidence:
  - status: 200
    url: https://www.pyxusinternational.com/.well-known/alliance-one-international-negative-control-7f3ab91c.json
  - status: 404
    url: https://www.pyxus.com/developers
  - status: 404
    url: https://www.pyxus.com/openapi.json
  - status: 404
    url: https://www.pyxus.com/.well-known/api-catalog
  reason: defunct
  state: none
created: '2026-04-19'
description: 'Alliance One International was a global leaf tobacco merchant that purchased, processed, and sold leaf tobacco to manufacturers of cigarettes and other consumer tobacco products. Founded in 2005 through the merger of Dimon Incorporated and Standard Commercial Corporation, Alliance One International became one of the world''s two largest leaf tobacco dealers. The company sourced tobacco from major growing regions including the United States, Brazil, Zimbabwe, Malawi, Turkey, and other countries. In 2018, Alliance One International changed its name to Pyxus International, reflecting a broader diversification strategy beyond tobacco into hemp, cannabis, and e-liquids. As an agricultural commodity trading business, Alliance One International did not maintain a public developer API program, and probes on 2026-09-01 found none at its successor either: pyxusinternational.com is now a parked domain and the live corporate site at www.pyxus.com publishes no API, SDK, webhook surface,
  or machine-readable specification.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alliance-one-international.png
layout: provider
modified: '2026-09-01'
name: Alliance One International
nav: Providers
network: true
overview: 'Alliance One International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tobacco, Agriculture, Commodities, Leaf Tobacco, and Manufacturing.


  Alliance One International''s developer surface includes support and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alliance-one-international/alliance-one-international-2026-07-25T195703.png
security:
- kind: domain-security
  name: Alliance One International Domain Security
  slug: alliance-one-international-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alliance-one-international
tags:
- Tobacco
- Agriculture
- Commodities
- Leaf Tobacco
- Manufacturing
website: https://www.pyxus.com
---
