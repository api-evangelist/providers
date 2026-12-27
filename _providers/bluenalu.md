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
  href: https://artifacts.apis.io/bluenalu/security/bluenalu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluenalu-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bluenalu/llms/bluenalu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluenalu-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.bluenalu.com/
- group: company
  title: ''
  type: About
  url: https://www.bluenalu.com/our-story
- group: company
  title: ''
  type: News
  url: https://www.bluenalu.com/news
- group: operate
  title: ''
  type: PressReleases
  url: https://www.bluenalu.com/press-releases
- group: operate
  title: ''
  type: FAQ
  url: https://www.bluenalu.com/frequently-asked-questions
- group: operate
  title: ''
  type: Contact
  url: https://www.bluenalu.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.indeed.com/cmp/Blue-Nalu,-Inc./jobs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluenalu.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluenalu.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.bluenalu.com/cookie-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bluenalu
- group: company
  title: ''
  type: Twitter
  url: https://x.com/bluenaluinc
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/bluenalu_stock/
created: '2026-07-31'
description: BlueNalu, Inc. is a San Diego, California cellular aquaculture company founded in 2017 by Lou Cooperhouse, Chris Somogyi and Chris Dammann that produces cell-cultivated seafood — real seafood grown directly from fish cells rather than harvested from the ocean. Its lead product is cell-cultivated bluefin tuna toro, marketed as "Seafood Without Compromise", targeted first at premium foodservice operators in the United States and then internationally. The company has raised approximately $84 million to date, including a Series B and a December 2025 insider-led convertible note and preferred stock financing led by Agronomics, Siddhi Capital and Lewis & Clark AgriFood, and was the first cell-cultivated seafood company admitted to the National Fisheries Institute. BlueNalu is a food and biotechnology producer; it publishes a marketing website and no public developer or API surface.
image: https://cdn.prod.website-files.com/69586681dfbbcb0713825a01/696460806a7c8b251d5ae895_Blue%20Nalu%20Webclip.png
layout: provider
modified: '2026-07-31'
name: BlueNalu
nav: Providers
network: true
overview: 'BlueNalu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cellular Agriculture, Cell-Cultivated Seafood, Alternative Protein, and Food Technology.


  BlueNalu''s developer surface includes product news, FAQ, and 13 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 6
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
  previous_composite: 8.3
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
screenshot: https://apis.io/screenshots/bluenalu/bluenalu-2026-08-07T162649.png
security:
- kind: domain-security
  name: BlueNalu Domain Security
  slug: bluenalu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluenalu
tags:
- Company
- Cellular Agriculture
- Cell-Cultivated Seafood
- Alternative Protein
- Food Technology
- Biotechnology
- Aquaculture
- Sustainability
website: https://www.bluenalu.com/
---
