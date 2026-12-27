---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The Advance Passenger Information System (APIS) collects pre-arrival and pre-departure manifest data on all passengers and crew members flown or sailed into and out of the United States. The eAPIS web
  name: APIS / eAPIS
  slug: apis-eapis
- description: ACE is the U.S. Single Window through which the trade community reports imports and exports and CBP and Partner Government Agencies determine admissibility. Trade users access ACE via the ACE Secure D
  name: Automated Commercial Environment (ACE)
  slug: ace
- description: AES is the system through which exporters file Electronic Export Information (EEI) for goods leaving the United States. AES is integrated with ACE and supports both EDI filings and the AESDirect web f
  name: Automated Export System (AES)
  slug: aes
- description: The AESDirect WebLink Inquiry API allows authorized partners to programmatically query AESDirect filings. CBP provides separate certification (test) and production environments for the API. This is on
  name: AESDirect WebLink Inquiry API
  slug: aesdirect-weblink-inquiry-api
- description: ACAS requires inbound air carriers and other eligible parties to submit advance air cargo data to CBP for security risk-based screening prior to loading on aircraft destined for the United States. ACA
  name: Air Cargo Advance Screening (ACAS)
  slug: acas
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/customs-and-border-protection/plans/customs-and-border-protection-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/customs-and-border-protection-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/customs-and-border-protection/rate-limits/customs-and-border-protection-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/customs-and-border-protection-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/customs-and-border-protection/finops/customs-and-border-protection-finops.yml
  title: ''
  type: FinOps
  url: finops/customs-and-border-protection-finops.yml
- group: auth
  href: https://artifacts.apis.io/customs-and-border-protection/security/customs-and-border-protection-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customs-and-border-protection-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/US-CBP
- group: company
  title: ''
  type: Website
  url: https://www.cbp.gov/
- group: other
  title: ''
  type: TradeAutomation
  url: https://www.cbp.gov/trade/automated
- group: other
  title: ''
  type: TradeOutreach
  url: https://www.cbp.gov/trade/stakeholder-engagement
- group: other
  title: ''
  type: ACEServiceDesk
  url: https://www.cbp.gov/contact/automated-broker-interface-service-desk
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.help.cbp.gov/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cbp.gov/newsroom
- group: other
  title: ''
  type: FOIA
  url: https://www.cbp.gov/site-policy-notices/foia
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cbp.gov/site-policy-notices/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/CBP
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-customs-and-border-protection/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/CustomsBorderProtect
- group: company
  title: ''
  type: Blog
  url: https://www.cbp.gov/rss.xml
- group: other
  href: https://artifacts.apis.io/customs-and-border-protection/privacy/customs-and-border-protection-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/customs-and-border-protection-privacy-policy.yml
created: '2024-12-03'
description: U.S. Customs and Border Protection (CBP) is the federal law enforcement agency within the Department of Homeland Security responsible for apprehending individuals attempting to enter the United States illegally, stemming the flow of illegal drugs and contraband, protecting agricultural and economic interests from harmful pests and diseases, protecting intellectual property, and regulating and facilitating international trade, collecting import duties, and enforcing U.S. trade laws. CBP's primary trade automation systems are the Automated Commercial Environment (ACE), the Automated Export System (AES), AESDirect, the Advance Passenger Information System (APIS / eAPIS), and the Air Cargo Advance Screening (ACAS) program. Trade integrations are predominantly delivered through Electronic Data Interchange (EDI) messaging via ACE, with a small set of CBP web services (e.g., the AESDirect WebLink Inquiry API) exposed for programmatic use.
finops:
- has_sources: false
  method: generated
  name: Customs and Border Protection Finops
  primary_unit: request
  service_category: API
  slug: customs-and-border-protection-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/customs-and-border-protection.png
layout: provider
modified: '2026-04-28'
name: Customs and Border Protection
nav: Providers
network: true
overview: 'Customs and Border Protection is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ACE, ACAS, AES, Borders, and Cargo.


  Customs and Border Protection''s developer surface includes YouTube channel, engineering blog, and 16 more developer resources.'
plans:
- name: Customs and Border Protection Plans Pricing
  plan_count: 3
  slug: customs-and-border-protection-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Customs and Border Protection Rate Limits
  slug: customs-and-border-protection-rate-limits
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/customs-and-border-protection/customs-and-border-protection-2026-06-20T175353.png
security:
- kind: domain-security
  name: Customs and Border Protection Domain Security
  slug: customs-and-border-protection-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: customs-and-border-protection
tags:
- ACE
- ACAS
- AES
- Borders
- Cargo
- CBP
- Customs
- Department of Homeland Security
- DHS
- EDI
- Export
- Federal Government
- Import
- International Trade
- Manifests
- Single Window
- Trade Compliance
website: https://www.cbp.gov/
---
