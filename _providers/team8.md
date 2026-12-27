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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://team8.vc/
- group: company
  title: ''
  type: About
  url: https://team8.vc/about/
- group: company
  title: ''
  type: Blog
  url: https://team8.vc/news/
- group: other
  title: ''
  type: Portfolio
  url: https://team8.vc/portfolio/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://team8.vc/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://team8.vc/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/team8/security/team8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/team8-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/team8/terms/team8-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/team8-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/team8/privacy/team8-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/team8-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/team8/ai-preferences/team8-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/team8-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/team8/data-license/team8-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/team8-data-license.yml
created: '2026-07-17'
description: Team8 is an Israel-based venture group that both creates and invests in companies, operating as a company-building foundry alongside a traditional venture-capital fund. Founded in 2014 by veterans of Israel's elite military technology units, the firm builds and backs startups across four domains — Cybersecurity, Software Infrastructure, Fintech, and Digital Health — and believes the greatest successes emerge at their intersections. Team8 pairs founders with capital, deep operating expertise, a community of enterprise CISOs and executives, and a hands-on venture-creation methodology it calls "success by design." It does not publish a public developer API; this profile captures Team8's corporate, portfolio, and insights web presence, surfaced into the API Evangelist network as a Bessemer Venture Partners portfolio lead.
image: https://team8.vc/wp-content/uploads/2025/12/Copy-of-new_logo_color@2x-100.jpg
layout: provider
modified: '2026-07-21'
name: Team8
nav: Providers
network: true
overview: 'Team8 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Software Infrastructure, Fintech, and Digital Health.


  Team8''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/team8/team8-2026-09-02T162650.png
security:
- kind: domain-security
  name: Team8 Domain Security
  slug: team8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: team8
tags:
- Company
- Cybersecurity
- Software Infrastructure
- Fintech
- Digital Health
- Venture Capital
- Venture Creation
- Company Builder
- Israel
website: https://team8.vc/
---
