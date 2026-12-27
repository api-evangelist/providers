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
  href: https://artifacts.apis.io/kandou/security/kandou-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kandou-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kandou.ai/
- group: company
  title: ''
  type: About
  url: https://www.kandou.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.kandou.ai/news-events
- group: operate
  title: ''
  type: Support
  url: https://www.kandou.ai/contact
- group: company
  title: ''
  type: Careers
  url: https://www.kandou.ai/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kandou.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kandou.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kandou-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/kandoubus
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@KandouAI
- group: commercial
  href: https://artifacts.apis.io/kandou/terms/kandou-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kandou-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kandou/privacy/kandou-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kandou-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kandou/eligibility/kandou-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kandou-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kandou/data-license/kandou-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kandou-data-license.yml
created: '2026-07-17'
description: Kandou (Kandou AI) is a fabless semiconductor company founded in 2011 by Amin Shokrollahi and headquartered in Lausanne, Switzerland. It designs high-speed, energy-efficient chip-to-chip interconnect technology built on its proprietary Copper MIMO / Chord Signaling architecture, which turns noise in copper channels into usable bandwidth for massively scalable AI systems. Products include the Glasswing chiplet interconnect IP, the Regli PCIe retimer, the Matterhorn USB4 retimer, the Zetti PCIe switch, and AI Fabric memory/networking platforms. Chord signaling has been adopted into JEDEC and OIF industry specifications. Backed by Bessemer Venture Partners across multiple rounds, Kandou raised a $225M round in March 2026 led by Maverick Silicon with strategic participation from SoftBank, Synopsys, Cadence, and Alchip. This is a hardware/semiconductor IP company with no public REST/GraphQL API, SDK, or developer platform surface.
image: https://cdn.prod.website-files.com/69d76d29d92505bbfe2e7d5f/6a50b381cf1faa49395f2ed2_Open%20graph.png
layout: provider
modified: '2026-07-19'
name: Kandou
nav: Providers
network: true
overview: 'Kandou is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, Chiplets, and Interconnect.


  Kandou''s developer surface includes engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.2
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
screenshot: https://apis.io/screenshots/kandou/kandou-2026-07-25T223448.png
security:
- kind: domain-security
  name: Kandou Domain Security
  slug: kandou-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kandou
tags:
- Company
- Semiconductors
- Hardware
- Chiplets
- Interconnect
- Ser Des
- AI Infrastructure
- Deep Tech
website: https://www.kandou.ai/
---
