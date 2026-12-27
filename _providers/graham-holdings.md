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
  href: https://artifacts.apis.io/graham-holdings/security/graham-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graham-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graham-holdings-company
- group: company
  title: ''
  type: Website
  url: https://www.ghco.com/
- group: company
  title: ''
  type: About
  url: https://www.ghco.com/about
- group: company
  title: ''
  type: Investor Relations
  url: https://www.ghco.com/investor-relations
- group: other
  title: Kaplan
  type: Subsidiary
  url: https://www.kaplan.com/
- group: other
  title: Graham Media Group
  type: Subsidiary
  url: https://www.grahammediagroup.com/
- group: other
  title: Social News Desk
  type: Subsidiary
  url: https://www.socialnewsdesk.com/
- group: other
  title: The Slate Group
  type: Subsidiary
  url: https://www.slate.com/
- group: other
  title: Foreign Policy
  type: Subsidiary
  url: https://foreignpolicy.com/
- group: other
  title: City Cast
  type: Subsidiary
  url: https://citycast.fm/
- group: other
  title: Code3
  type: Subsidiary
  url: https://code3.com/
- group: other
  title: Graham Healthcare Group
  type: Subsidiary
  url: https://grahamhealthcaregroup.com/
- group: other
  title: Hoover Treated Wood Products
  type: Subsidiary
  url: https://www.frtw.com/
- group: other
  title: Joyce/Dayton
  type: Subsidiary
  url: https://www.joycedayton.com/
- group: other
  title: Group Dekko
  type: Subsidiary
  url: https://www.groupdekko.com/
- group: other
  title: Forney
  type: Subsidiary
  url: https://www.forneycorp.com/
- group: other
  title: Graham Automotive
  type: Subsidiary
  url: https://www.grahamholdings.com/
- group: other
  title: Clyde's Restaurant Group
  type: Subsidiary
  url: https://www.clydes.com/
- group: other
  title: Framebridge
  type: Subsidiary
  url: https://www.framebridge.com/
created: '2026-03-24'
description: 'Graham Holdings (NYSE: GHC) is a diversified holding company with operations in education, television broadcasting, digital media, manufacturing, healthcare, automotive, restaurants, and custom framing. Principal subsidiaries include Kaplan (educational services), Graham Media Group and Social News Desk (broadcasting and social media tools), The Slate Group and Foreign Policy (digital publishing), Code3 and City Cast (digital marketing and local news), Hoover Treated Wood Products, Joyce/Dayton, Group Dekko, and Forney (manufacturing), Graham Healthcare Group (home health and hospice), Graham Automotive (dealerships), Clyde''s Restaurant Group (including Old Ebbitt Grill), and Framebridge (online custom framing). No public developer APIs have been identified across the portfolio.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graham-holdings.png
layout: provider
modified: '2026-06-02'
name: Graham Holdings
nav: Providers
network: true
overview: Graham Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Broadcasting, Conglomerate, Custom Framing, and Digital Media.
press:
- date: ''
  title: A Look At Graham Holdings (GHC) Valuation Following ...
  url: https://simplywall.st/stocks/us/consumer-services/nyse-ghc/graham-holdings/news/a-look-at-graham-holdings-ghc-valuation-following-deciles-ne
- date: ''
  title: 2025 ANNUAL LETTER TO OUR SHAREHOLDERS
  url: https://www.ghco.com/static-files/1fcdfcb7-4d8f-4ca1-8a57-7d5d508f9246
- date: ''
  title: Form 10-K for Graham Holdings Co filed 02/26/2025
  url: https://www.ghco.com/static-files/d43e6f46-dc9b-4822-857a-4ee153433587
- date: ''
  title: Graham Holdings Company (GHC-N) Press Releases
  url: https://www.theglobeandmail.com/investing/markets/stocks/GHC-N/pressreleases/
- date: ''
  title: 'Graham Holdings (GHC): Evaluating Valuation After ...'
  url: https://finance.yahoo.com/news/graham-holdings-ghc-evaluating-valuation-090900483.html
random_paper: 5
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 6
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
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Graham Holdings Domain Security
  slug: graham-holdings-domain-security
  summary_line: TLSv1.3 · DMARC
slug: graham-holdings
tags:
- Automotive
- Broadcasting
- Conglomerate
- Custom Framing
- Digital Media
- Education
- Healthcare
- Holding Company
- Manufacturing
- Media
- Publishing
- Restaurant
- Fortune 1000
website: https://www.ghco.com/
---
