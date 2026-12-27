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
- group: agent
  href: https://artifacts.apis.io/goforward/llms/goforward-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goforward-llms.txt
- group: other
  href: https://artifacts.apis.io/goforward/hosts/goforward-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goforward-hosts.yml
- group: other
  href: https://artifacts.apis.io/goforward/vendors/goforward-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goforward-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forward.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forward.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://forward.com/news/
- group: auth
  href: https://artifacts.apis.io/goforward/security/goforward-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goforward-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forward.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://assets.forward.com/mcp
  - status: 403
    url: https://assets-av.forward.com/mcp
  - status: 200
    url: https://forward.com/
  - status: 403
    url: https://forgeglobal.com/goforward_stock/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: The Forward is a leading American Jewish news organization delivering in-depth reporting, analysis, and commentary on politics, culture, and community issues. It provides a digital platform with sections for News, Opinion, Culture, Food, Israel, and Yiddish content, along with podcasts, newsletters, and events. The site also offers membership options, a store, and avenues for supporting independent journalism.
image: https://forward.com/wp-content/themes/studio-simpatico/svgs/logo.svg
layout: provider
modified: '2026-12-02'
name: Forward
nav: Providers
network: true
overview: Forward is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include News, Media, Jewish, Non-Profit, and Publishing.
random_paper: 11
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.5
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/goforward/goforward-2026-12-08T212716.png
security:
- kind: domain-security
  name: Forward Domain Security
  slug: goforward-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goforward
tags:
- News
- Media
- Jewish
- Non-Profit
- Publishing
- Company
website: https://forward.com/
---
