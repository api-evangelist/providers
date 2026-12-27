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
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/chesapeake-energy/security/chesapeake-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chesapeake-energy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chesapeake-energy
- group: company
  title: ''
  type: Website
  url: https://www.chk.com
- group: other
  title: Expand Energy Corporation
  type: ParentOrganization
  url: https://www.expandenergy.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.chk.com
- group: start
  title: Owner Online Accounts
  type: OwnerPortal
  url: https://secure.pdsenergy.com/chesapeake/login.asp
- group: operate
  title: ''
  type: Contact
  url: http://www.chk.com/contact
- group: other
  title: ''
  type: SECFilings
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000895126
- group: other
  title: ''
  type: ExpandEnergyHome
  url: https://www.expandenergy.com
- group: other
  title: Operations
  type: Operations
  url: ''
- group: other
  title: Services
  type: Services
  url: ''
created: '2026-03-23'
description: Chesapeake Energy Corporation was an independent oil and natural gas exploration and production company headquartered in Oklahoma City, Oklahoma, focused on unconventional natural gas and oil fields onshore in the United States. In October 2024, Chesapeake combined with Southwestern Energy to form Expand Energy Corporation, which now operates as the largest natural gas producer in the United States. Chesapeake Energy does not currently expose a public developer API; royalty owners and partners interact through the Owner Online Accounts portal, and investors are served via the Expand Energy investor relations site.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chesapeake-energy.png
layout: provider
modified: '2026-04-23'
name: Chesapeake Energy
nav: Providers
network: true
overview: Chesapeake Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Expand Energy, Exploration, Marcellus, and Natural Gas.
press:
- date: ''
  title: Chesapeake Energy
  url: https://decarbonfuse.com/companies/chesapeake-energy
- date: ''
  title: Chesapeake Energy Corp. is buying Southwestern ...
  url: https://www.facebook.com/Investopedia/posts/chesapeake-energy-corp-is-buying-southwestern-energy-co-to-become-the-largest-na/765851035566707/
- date: ''
  title: Chesapeake Energy Corporation Consolidates ...
  url: https://www.prnewswire.com/news-releases/chesapeake-energy-corporation-consolidates-haynesville-with-at--market-acquisition-of-vine-energy-inc-301353004.html
- date: ''
  title: Chesapeake Energy Corporation Announces Completion of ...
  url: https://via.ritzau.dk/pressemeddelelse/131109/chesapeake-energy-corporation-announces-completion-of-232-billion-utica-shale-joint-venture-transaction-with-total-ep-usa-inc?publisherId=90456
- date: ''
  title: tm243657-1_s4 - none - 58.1072356s
  url: https://www.sec.gov/Archives/edgar/data/895126/000110465924029464/tm243657-1_s4.htm
random_paper: 9
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chesapeake-energy/chesapeake-energy-2026-06-20T174301.png
security:
- kind: domain-security
  name: Chesapeake Energy Domain Security
  slug: chesapeake-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chesapeake-energy
tags:
- Energy
- Expand Energy
- Exploration
- Marcellus
- Natural Gas
- Natural Gas Liquids
- Oil
- Oklahoma City
- Production
- Unconventional
- Fortune 500
use_cases:
- name: Domestic Natural Gas Supply
- name: LNG Feedgas Supply
- name: Power Generation Fuel Supply
- name: Oil and NGL Production
- name: Royalty Owner Servicing
website: https://www.chk.com
---
