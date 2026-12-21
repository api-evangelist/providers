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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/time-warner/security/time-warner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/time-warner-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/timewarner
- group: company
  title: ''
  type: Website
  url: https://www.wbd.com/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Time_Warner
- group: other
  title: ''
  type: Successor
  url: https://www.wbd.com/
- group: company
  title: ''
  type: News
  url: https://www.wbd.com/news/
created: '2026-05-03'
description: Time Warner was a Fortune 500 American multinational mass media and entertainment conglomerate, one of the largest media companies in the world until its acquisition by AT&T in 2018. It operated major brands including HBO, CNN, Turner Broadcasting, Warner Bros., and DC Comics. After the AT&T acquisition it was rebranded as WarnerMedia. In 2022, WarnerMedia merged with Discovery Inc. to form Warner Bros. Discovery. Time Warner did not offer a public developer API platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/time-warner.png
json_schemas:
- name: Time Warner Media Asset
  property_count: 11
  slug: time-warner-media-asset
json_structures:
- name: Time Warner Media Asset Structure
  property_count: 0
  slug: time-warner-media-asset-structure
jsonld:
- class_count: 12
  name: Time Warner Context
  property_count: 0
  slug: time-warner-context
layout: provider
modified: '2026-05-03'
name: Time Warner
nav: Providers
network: true
overview: 'Time Warner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Entertainment, Media, Streaming, Television, and Fortune 500.


  The Time Warner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Time Warner''s developer surface includes product news and 5 more developer resources.'
press:
- date: ''
  title: 'Mega merger alert: AT&T to pay $85 billion for Time Warner'
  url: https://mashable.com/article/att-time-warner-deal-80-billion
- date: ''
  title: AT&T Reaches Deal to Buy Time Warner for $85.4 Billion
  url: https://www.wsj.com/articles/at-t-reaches-deal-to-buy-time-warner-for-more-than-80-billion-1477157084
- date: ''
  title: ACLU Sees "Step Forward" in Government Monitoring of ...
  url: https://www.aclu.org/press-releases/aclu-sees-step-forward-government-monitoring-aoltime-warner-merger
- date: ''
  title: Join TPI for a Conference - The AT&T/Time Warner Decision
  url: https://techpolicyinstitute.org/publications/antitrust-and-competition/join-tpi-for-a-conference-the-att-time-warner-decision-what-it-means-for-technology-and-media-mergers/
- date: ''
  title: Trullion Newsroom | Press Releases & Company Updates
  url: https://trullion.com/newsroom/
- date: ''
  title: Time Warner Cable Stockholders Approve Merger With Comcast
  url: https://www.worktruckonline.com/125881/time-warner-cable-stockholders-approve-merger-with-comcast
- date: ''
  title: Collapse of Comcast-Time Warner Cable Merger is a ' ...
  url: https://www.newamerica.org/insights/collapse-of-comcast-time-warner-cable-merger-is-a-tremendous-victory-for-consumers-and-broadband-competition/
- date: ''
  title: Media Consolidation — News & Updates from Open MIC
  url: https://www.openmic.org/news/category/Media+Consolidation
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Time Warner — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: time-warner-jsonschema-spectral-rules
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/time-warner/time-warner-2026-06-20T195359.png
security:
- kind: domain-security
  name: Time Warner Domain Security
  slug: time-warner-domain-security
  summary_line: TLSv1.3 · DMARC
slug: time-warner
tags:
- Entertainment
- Media
- Streaming
- Television
- Fortune 500
website: https://www.wbd.com/
---
