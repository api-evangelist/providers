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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing access to ecological data and analytics services.
  name: Biome API
  slug: biome-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://biome.co.jp/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://biome.co.jp/news/feed/
- group: agent
  href: https://artifacts.apis.io/biomejapan/well-known/biomejapan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biomejapan-well-known.yml
- group: other
  href: https://artifacts.apis.io/biomejapan/hosts/biomejapan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biomejapan-hosts.yml
- group: auth
  href: https://artifacts.apis.io/biomejapan/security/biomejapan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biomejapan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biome.co.jp
- group: docs
  title: ''
  type: Documentation
  url: https://biome.co.jp/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biome.co.jp/appmessage/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biome.co.jp/privacy-policy/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://biome.co.jp/security-policy/
- group: commercial
  href: https://artifacts.apis.io/biomejapan/terms/biomejapan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biomejapan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biomejapan/eligibility/biomejapan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biomejapan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biomejapan/ai-preferences/biomejapan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biomejapan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biomejapan/data-license/biomejapan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biomejapan-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://biome.co.jp/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-28'
description: Biomejapan, operating under the brand Biome Inc., provides comprehensive nature data platforms and ecological analytics solutions for corporations and governments in Japan. Leveraging the country’s largest real‑time biological distribution dataset, the company offers APIs and services that enable monitoring, protection, and enrichment of natural environments, supporting sustainability initiatives and regulatory compliance.
image: https://biome.co.jp/wp/wp-content/uploads/2023/02/service-biome2x.png
layout: provider
modified: '2026-10-06'
name: Biomejapan
nav: Providers
network: true
overview: 'Biomejapan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Ecology, Sustainability, and Japan.


  Biomejapan''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biomejapan/biomejapan-2026-10-11T102323.png
security:
- kind: domain-security
  name: Biomejapan Domain Security
  slug: biomejapan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biomejapan
tags:
- Company
- Data
- Ecology
- Sustainability
- Japan
website: https://biome.co.jp
---
