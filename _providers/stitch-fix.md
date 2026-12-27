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
  href: https://artifacts.apis.io/stitch-fix/security/stitch-fix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stitch-fix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stitchfix.com
- group: company
  title: Multithreaded Technology Blog
  type: Blog
  url: https://multithreaded.stitchfix.com
- group: build
  title: Stitch Fix Technology
  type: GitHubOrganization
  url: https://github.com/stitchfix
- group: operate
  title: Stitch Fix Support
  type: Support
  url: https://support.stitchfix.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stitchfix.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stitchfix.com/terms
created: '2026-07-17'
description: 'Stitch Fix is an online personal styling service that pairs data science and machine learning with expert human stylists to send customers curated shipments ("Fixes") of apparel, footwear, and accessories selected to their size, budget, and style preferences. Founded in 2011 and publicly traded (NASDAQ: SFIX), the company operates a direct-to-consumer retail model across womens, mens, and kids categories. Stitch Fix does not publish a public developer API or developer portal; its engineering team shares its data-science and platform work through the Multithreaded technology blog and open-source projects on GitHub. This profile captures the company''s public web, security, and engineering surfaces.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stitch-fix.png
layout: provider
modified: '2026-07-21'
name: Stitch Fix
nav: Providers
network: true
overview: 'Stitch Fix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Fashion.


  Stitch Fix''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 9.6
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
screenshot: https://apis.io/screenshots/stitch-fix/stitch-fix-2026-09-02T160906.png
security:
- kind: domain-security
  name: Stitch Fix Domain Security
  slug: stitch-fix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stitch-fix
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Fashion
- Apparel
- Personalization
- Styling
website: https://www.stitchfix.com
---
