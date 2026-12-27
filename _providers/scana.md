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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/scana/security/scana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scana-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scana
- group: company
  title: ''
  type: Website
  url: https://www.scanaenergy.com/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/SCANA
- group: other
  title: ''
  type: Parent Company
  url: https://www.dominionenergy.com/
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/scana/refs/heads/main/vocabulary/scana-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/scana/refs/heads/main/json-ld/scana-context.jsonld
created: '2026-05-02'
description: SCANA Corporation was an American regulated electric and natural gas public utility headquartered in Cayce, South Carolina. Its primary subsidiaries included South Carolina Electric & Gas (SCE&G), which provided electric and natural gas service to approximately 660,000 electric customers in South Carolina, and PSNC Energy, which served over one million natural gas customers in North Carolina and Georgia. SCANA was acquired by Dominion Energy in January 2019, after which the SCANA, SCE&G, and PSNC names were retired and operations were integrated into Dominion Energy's Southeast Energy Group. SCANA Energy Natural Gas continues to operate as a retail natural gas marketer in Georgia.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scana.png
jsonld:
- class_count: 0
  name: Scana Context
  property_count: 14
  slug: scana-context
layout: provider
modified: '2026-05-02'
name: SCANA
nav: Providers
network: true
overview: 'SCANA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Utility, Energy, Fortune 1000, Natural Gas, and South Carolina.


  The SCANA catalog on APIs.io includes 1 JSON-LD context.'
press:
- date: ''
  title: NextEra Energy is seeking to acquire Dominion ...
  url: https://www.facebook.com/ABC11/posts/nextera-energy-is-seeking-to-acquire-dominion-energy-in-an-all-stock-deal-valued/1443721304455904/
- date: ''
  title: 'UPDATE: Long-term effects Of SCANA & Dominion merger'
  url: https://www.wrdw.com/content/news/Dominion-Energy-and-SCANA-combine-503800961.html
- date: ''
  title: SEC Charges South Carolina Energy Companies, Former ...
  url: https://www.sec.gov/newsroom/press-releases/2020-44
- date: ''
  title: Dominion Energy Combines With SCANA Corporation
  url: https://www.prnewswire.com/news-releases/dominion-energy-combines-with-scana-corporation-300771751.html
- date: ''
  title: Dominion Energy, SCANA Announce All-Stock Merger ...
  url: https://www.prnewswire.com/news-releases/dominion-energy-scana-announce-all-stock-merger-with-1000-immediate-cash-payment-to-average-south-carolina-electric--gas-residential-electric-customer-after-closing-300576938.html
random_paper: 38
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 13.2
      score: 6.7
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scana/scana-2026-06-20T193508.png
security:
- kind: domain-security
  name: SCANA Domain Security
  slug: scana-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: scana
tags:
- Electric Utility
- Energy
- Fortune 1000
- Natural Gas
- South Carolina
- Utility
website: https://www.scanaenergy.com/
---
