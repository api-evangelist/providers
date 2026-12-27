---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://barkbox.com'', ''status'': 301, ''note'': ''declared website redirects to https://bark.co/ — a different registrable domain (barkbox.com -> bark.co), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/barkbox/security/barkbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barkbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://barkbox.com
- group: company
  title: Corporate Site
  type: Website
  url: https://bark.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/barkbox
- group: company
  title: ''
  type: Blog
  url: https://bark.co/blogs/bark-post
- group: operate
  title: FAQs
  type: Support
  url: https://bark.co/pages/faqs
- group: operate
  title: Contact
  type: Support
  url: https://bark.co/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bark.co/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bark.co/policies/privacy-policy
- group: company
  title: ''
  type: About
  url: https://bark.co/pages/about
- group: commercial
  href: https://artifacts.apis.io/barkbox/terms/barkbox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barkbox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barkbox/privacy/barkbox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barkbox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/barkbox/eligibility/barkbox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/barkbox-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/barkbox/data-license/barkbox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/barkbox-data-license.yml
created: '2026-07-17'
description: 'BARK, Inc. (operating as BarkBox) is a New York-based dog-focused consumer company founded in 2011 by Henrik Werdelin and Matt Meeker, serving over two million dogs monthly through its BarkBox and Super Chewer subscription boxes, the BARK Bright dental line, the BARK Air pet travel experience, and retail distribution. The company went public via a SPAC merger in 2021 (NYSE: BARK). BarkBox does not operate a public developer program or externally documented API portal; its engineering surface is a set of mostly-internal Ruby services and open-source libraries published under the github.com/barkbox organization (including the barkbox_client Ruby API client and cursor-pagination gems). This profile was surfaced as a Slow Ventures portfolio company and enriched with verified public identity and domain-security signals.'
image: https://bark.co/cdn/shop/files/bark-og-image-logo-1200x600.png
layout: provider
modified: '2026-07-18'
name: BARK (BarkBox)
nav: Providers
network: true
overview: 'BARK (BarkBox) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pets, E-Commerce, Subscription, and Consumer.


  BARK (BarkBox)''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.98
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/barkbox/barkbox-2026-08-07T162144.png
security:
- kind: domain-security
  name: BARK (BarkBox) Domain Security
  slug: barkbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: barkbox
tags:
- Company
- Pets
- E-Commerce
- Subscription
- Consumer
- Direct to Consumer
- Retail
website: https://barkbox.com
---
