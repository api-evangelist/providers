---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.supervalu.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.unfi.com/ — a different registrable domain (supervalu.com -> unfi.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/supervalu/security/supervalu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supervalu-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/supervalu
- group: company
  title: ''
  type: Website
  url: https://www.supervalu.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.unfi.com
- group: start
  title: ''
  type: Supplier Portal
  url: https://www.myunfi.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/SuperValu_(United_States)
created: '2026-03-24'
description: SuperValu was one of the largest grocery retail and wholesale distribution companies in the United States before being acquired by United Natural Foods (UNFI) in 2018 for $2.9 billion. SuperValu operated retail grocery stores under multiple banners and provided wholesale distribution services. The supervalu.com domain now redirects to UNFI's wholesale food distribution platform. Suppliers interact with UNFI/SuperValu distribution through EDI (Electronic Data Interchange) and the myUNFI supplier portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supervalu.png
layout: provider
modified: '2026-05-02'
name: SuperValu
nav: Providers
network: true
overview: SuperValu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Grocery, Retail, Wholesale, Food Distribution, and Supply Chain.
press:
- date: ''
  title: Press Releases
  url: https://www.ftc.gov/news-events/news/press-releases?initialSessionID=143-7076058-2863733&page=104
- date: ''
  title: SUPERVALU investing in tech transformation to better compete ...
  url: https://www.ciodive.com/news/supervalu-investing-in-tech-transformation-to-better-compete-in-grocery-bus/444942/
- date: ''
  title: Meadhbh Hurley - SuperValu
  url: https://ie.linkedin.com/in/meadhbhhurley6567
- date: ''
  title: UNFI Completes Transformative Acquisition Of SUPERVALU
  url: https://www.prnewswire.com/news-releases/unfi-completes-transformative-acquisition-of-supervalu-300735117.html
- date: ''
  title: 'AI in action: the companies using the tech to power ahead'
  url: https://tekenable.com/ai-in-action-the-companies-using-the-tech-to-power-ahead/
random_paper: 39
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.22
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supervalu/supervalu-2026-10-11T130456.png
security:
- kind: domain-security
  name: SuperValu Domain Security
  slug: supervalu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: supervalu
tags:
- Grocery
- Retail
- Wholesale
- Food Distribution
- Supply Chain
- EDI
- Consumer Goods
- UNFI
- Fortune 500
website: https://www.supervalu.com
---
