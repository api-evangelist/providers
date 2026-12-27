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
  href: https://artifacts.apis.io/storyboarder/hosts/storyboarder-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/storyboarder-hosts.yml
- group: other
  href: https://artifacts.apis.io/storyboarder/vendors/storyboarder-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/storyboarder-vendors.yml
- group: auth
  href: https://artifacts.apis.io/storyboarder/security/storyboarder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storyboarder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sumugi.com
- group: company
  title: ''
  type: Blog
  url: https://sumugi.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://sumugi.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://sumugi.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sumugi.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sumugi.com/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sumugi.com/legal/privacy-policy
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/PxTkpeyFDc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Storyboardercom
- group: other
  title: ''
  type: X
  url: https://x.com/storyboarder3D
coverage:
  checked: '2026-12-23'
  detail: Storyboarder Inc. (now branded Sumugi; storyboarder.com redirects to sumugi.com) runs a consumer comic-creation web app whose site, sitemap and help resources mention no API, SDK, developer portal or llms.txt, and api.sumugi.com does not resolve.
  evidence:
  - status: 200
    url: https://sumugi.com/
  - status: 200
    url: https://sumugi.com/sitemap.xml
  - status: 404
    url: https://sumugi.com/llms.txt
  - status: 404
    url: https://sumugi.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Storyboarder, Inc. is a Y Combinator-backed Delaware company that builds Sumugi (formerly Storyboarder), a browser-based platform to create, share and read comics without drawing: creators stage scenes in 3D, pose characters (including uploaded VRoid models), apply expressions, frame shots and arrange them on a 2D page layout with speech balloons, then publish stories and series to a reader community with a character hub, contests and an asset marketplace. storyboarder.com now redirects to sumugi.com. The company publishes no public developer API, SDK or machine-readable contract.'
image: https://sumugi.com/images/hero-comic-strips.jpg
layout: provider
modified: '2026-12-23'
name: Storyboarder
nav: Providers
network: true
overview: 'Storyboarder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Comics, Creative Tools, 3D, and Storytelling.


  Storyboarder''s developer surface includes engineering blog, documentation, YouTube channel, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.23
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Storyboarder Domain Security
  slug: storyboarder-domain-security
  summary_line: TLSv1.3 · DMARC
slug: storyboarder
tags:
- Company
- Comics
- Creative Tools
- 3D
- Storytelling
- Creator Platform
- Consumer
website: https://sumugi.com
---
