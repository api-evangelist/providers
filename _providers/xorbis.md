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
  href: https://artifacts.apis.io/xorbis/llms/xorbis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xorbis-llms.txt
- group: other
  href: https://artifacts.apis.io/xorbis/hosts/xorbis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xorbis-hosts.yml
- group: other
  href: https://artifacts.apis.io/xorbis/vendors/xorbis-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xorbis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xorbis/security/xorbis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xorbis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xorbis.com/
- group: company
  title: ''
  type: About
  url: https://www.xorbis.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.xorbis.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.xorbis.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.xorbis.com/careers
- group: other
  title: ''
  type: Listing
  url: https://equityzen.com/company/xorbis
coverage:
  checked: '2026-12-25'
  detail: www.xorbis.com (an imweb-hosted site for an immersive-media exhibition company) links no API, developer or docs page, and the contract paths probed on it (/openapi.json, /swagger.json, /api-docs, /wsdl, /asyncapi.yaml) all return 404, so there is no published contract or developer program.
  evidence:
  - status: 200
    url: https://www.xorbis.com/
  - status: 404
    url: https://www.xorbis.com/openapi.json
  - status: 404
    url: https://www.xorbis.com/swagger.json
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Xorbis ((주)엑스오비스, XORBIS) is a Seoul, South Korea based immersive media company founded in 2000 that designs and builds experiential digital exhibitions, museum and exhibition-hall content, media facades, LED media walls and interactive spaces using realistic media and XR technology. Its own products include the SketcherX artistic performing humanoid robot, Holo PanoramaX immersive holograms, AI daily-generation generative content, and the MuseumX converged-media theme park in Sokcho. No public developer API or developer portal is published on its website.
image: https://cdn.imweb.me/upload/S20240425dacda151281f6/1186a6d542122.png
layout: provider
modified: '2026-12-25'
name: Xorbis
nav: Providers
network: true
overview: 'Xorbis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Immersive Media, Digital Exhibitions, Media Facade, and Extended Reality.


  Xorbis'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xorbis Domain Security
  slug: xorbis-domain-security
  summary_line: TLSv1.3
slug: xorbis
tags:
- Company
- Immersive Media
- Digital Exhibitions
- Media Facade
- Extended Reality
- Robotics
- Generative AI
- South Korea
website: https://www.xorbis.com/
---
