---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.neimanmarcusgroup.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.exemplarluxurygroup.com/ — a different registrable domain (neimanmarcusgroup.com -> exemplarluxurygroup.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/neiman-marcus-group/security/neiman-marcus-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neiman-marcus-group-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neiman-marcus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neimanmarcusgroup
- group: company
  title: ''
  type: Website
  url: https://www.neimanmarcusgroup.com
created: '2026-03-24'
description: Neiman Marcus Group is an American chain of luxury department stores selling designer apparel, accessories, jewelry, beauty, home, and gifts under the Neiman Marcus, Bergdorf Goodman, and Last Call banners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neiman-marcus-group.png
layout: provider
modified: '2026-04-28'
name: Neiman Marcus Group
nav: Providers
network: true
overview: Neiman Marcus Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Luxury, Department Store, and Fortune 1000.
press:
- date: ''
  title: Saks Global Announces Additional Actions to Strengthen Luxury Retail Positioning and Drive Profitable and Sustainable Growth
  url: https://www.saksglobal.com/2026-02-10-Saks-Global-Announces-Additional-Actions-to-Strengthen-Luxury-Retail-Positioning-and-Drive-Profitable-and-Sustainable-Growth
- date: ''
  title: Saks Global Enters into Restructuring Support Agreement with Its Capital Partners
  url: https://www.saksglobal.com/2026-04-02-Saks-Global-Enters-into-Restructuring-Support-Agreement-with-Its-Capital-Partners
- date: ''
  title: Saks Global Receives Disclosure Statement Approval, Advancing Toward Confirmation and Emergence
  url: https://www.saksglobal.com/2026-05-01-Saks-Global-Receives-Disclosure-Statement-Approval,-Advancing-Toward-Confirmation-and-Emergence
- date: ''
  title: HBC completes acquisition of Neiman Marcus Group
  url: https://www.rbccm.com/en/expertise/transactions/deal.page?dcr=templatedata/rbccm/deals/data/2025/01/hbc_completes_acquisition_of_neiman_marcus_group
- date: ''
  title: Saks Global Advances Store Portfolio Optimization to Solidify Position as the Premier Luxury Destination and Drive Sustainable Growth
  url: https://www.saksglobal.com/2026-03-06-Saks-Global-Advances-Store-Portfolio-Optimization-to-Solidify-Position-as-the-Premier-Luxury-Destination-and-Drive-Sustainable-Growth
- date: ''
  title: Saks Promises 'Innovation' After Neiman Marcus Acquisition
  url: https://www.pymnts.com/news/retail/2024/saks-promises-innovation-and-growth-after-completing-neiman-marcus-acquisition/
- date: ''
  title: Saks Global Secures Access to Additional $300 Million of $1.75 Billion in Committed Capital
  url: https://www.saksglobal.com/2026-03-16-Saks-Global-Secures-Access-to-Additional-300-Million-of-1-75-Billion-in-Committed-Capital
- date: ''
  title: Saks Global Announces Additional Actions to Strengthen ...
  url: https://www.prnewswire.com/news-releases/saks-global-announces-additional-actions-to-strengthen-luxury-retail-positioning-and-drive-profitable-and-sustainable-growth-302684169.html
random_paper: 10
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neiman-marcus-group/neiman-marcus-group-2026-06-20T190125.png
security:
- kind: domain-security
  name: Neiman Marcus Group Domain Security
  slug: neiman-marcus-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neiman-marcus-group
tags:
- Retail
- Luxury
- Department Store
- Fortune 1000
website: https://www.neimanmarcusgroup.com
---
