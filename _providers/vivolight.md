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
  href: https://artifacts.apis.io/vivolight/hosts/vivolight-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vivolight-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.vivolight.com/articlecategory/news
- group: auth
  href: https://artifacts.apis.io/vivolight/security/vivolight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivolight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vivolight.com/
- group: company
  title: ''
  type: About
  url: https://www.vivolight.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.vivolight.com/support
- group: operate
  title: ''
  type: Contact
  url: https://www.vivolight.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.vivolight.com/blogcategory/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vivolight.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vivolight/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@vivolight_Medical
coverage:
  checked: '2026-12-24'
  detail: Vivolight's site (www.vivolight.com and its ar/de/es/fr/it language hosts) is a medical-device product catalog with no API, developer, docs or GitHub link, and pre-flight contract discovery found no OpenAPI, AsyncAPI, GraphQL or MCP surface on any of those hosts.
  evidence:
  - status: 200
    url: https://www.vivolight.com/
  - status: 200
    url: https://www.vivolight.com/support
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vivolight (Vivolight Medical) is a Shenzhen-based medical device company, founded in 2012 with an R&D center in Xi'an, that develops and manufactures laser-based minimally invasive interventional diagnostic and therapeutic devices. Its portfolio includes intravascular OCT imaging systems and catheters, laser atherectomy systems for peripheral intervention, and projection and AR vein finders for vascular access. The company publishes no public API, developer portal or API documentation on its website.
image: https://www.vivolight.com/storage/uploads/images/202508/19/1755575758_Drkz88DFPx.png
layout: provider
modified: '2026-12-24'
name: Vivolight
nav: Providers
network: true
overview: 'Vivolight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Medical Imaging, and Optical Coherence Tomography.


  Vivolight''s developer surface includes support, engineering blog, YouTube channel, and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vivolight Domain Security
  slug: vivolight-domain-security
  summary_line: TLSv1.3
slug: vivolight
tags:
- Company
- Medical Devices
- Healthcare
- Medical Imaging
- Optical Coherence Tomography
- Lasers
- Cardiology
- China
website: https://www.vivolight.com/
---
