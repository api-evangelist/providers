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
  - '{''url'': ''https://home.treasury.gov/policy-issues/international/the-committee-on-foreign-investment-in-the-united-states-cfius'', ''status'': 302, ''note'': ''declared website redirects to https://www.cfius.gov/ — a different registrable domain (treasury.gov -> cfius.gov), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 3
apis:
- description: CFIUS publishes an annual report to Congress summarizing covered transactions reviewed during the prior calendar year, statistics on notices, declarations, withdrawn cases, and presidential decisions.
  name: CFIUS Annual Report to Congress
  slug: annual-reports
- description: 'CFIUS provides guidance for parties submitting declarations (short-form filings) and joint voluntary notices (full-form filings) for covered transactions. The Treasury maintains forms, FAQs, and case '
  name: CFIUS Declarations and Notices Guidance
  slug: declarations-and-notices
- description: The CFIUS regulatory framework is published in 31 CFR Parts 800, 801, and 802, and is anchored in Section 721 of the Defense Production Act as amended by FIRRMA. Regulations and statutes are available
  name: CFIUS Regulations and Statutes
  slug: regulations
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/committee-on-foreign-investment-in-the-united-states/plans/committee-on-foreign-investment-in-the-united-states-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/committee-on-foreign-investment-in-the-united-states-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/committee-on-foreign-investment-in-the-united-states/rate-limits/committee-on-foreign-investment-in-the-united-states-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/committee-on-foreign-investment-in-the-united-states-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/committee-on-foreign-investment-in-the-united-states/finops/committee-on-foreign-investment-in-the-united-states-finops.yml
  title: ''
  type: FinOps
  url: finops/committee-on-foreign-investment-in-the-united-states-finops.yml
- group: auth
  href: https://artifacts.apis.io/committee-on-foreign-investment-in-the-united-states/security/committee-on-foreign-investment-in-the-united-states-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/committee-on-foreign-investment-in-the-united-states-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://home.treasury.gov/policy-issues/international/the-committee-on-foreign-investment-in-the-united-states-cfius
- group: docs
  title: ''
  type: Documentation
  url: https://home.treasury.gov/policy-issues/international/the-committee-on-foreign-investment-in-the-united-states-cfius/cfius-laws-and-guidance
- group: docs
  title: ''
  type: Reference
  url: https://www.ecfr.gov/current/title-31/subtitle-B/chapter-VIII
- group: other
  title: ''
  type: Reports
  url: https://home.treasury.gov/policy-issues/international/the-committee-on-foreign-investment-in-the-united-states-cfius/cfius-reports-and-tables
- group: operate
  title: ''
  type: FAQ
  url: https://home.treasury.gov/policy-issues/international/the-committee-on-foreign-investment-in-the-united-states-cfius/cfius-frequently-asked-questions-faqs
created: '2024-12-03'
description: The Committee on Foreign Investment in the United States (CFIUS) is an inter-agency committee chaired by the U.S. Department of the Treasury that reviews certain foreign investment transactions for national security implications. CFIUS reviews are governed by the Defense Production Act and Section 721, and were significantly strengthened by the Foreign Investment Risk Review Modernization Act of 2018 (FIRRMA). On September 15, 2022, President Biden issued Executive Order 14083 directing CFIUS to focus on emerging national security risks. CFIUS work is largely confidential, and the public-facing surface is limited to regulations, annual reports to Congress, FAQs, declarations and notices guidance, and case studies.
finops:
- has_sources: false
  method: generated
  name: Committee on Foreign Investment in the United States Finops
  primary_unit: request
  service_category: API
  slug: committee-on-foreign-investment-in-the-united-states-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/committee-on-foreign-investment-in-the-united-states.png
layout: provider
modified: '2026-04-28'
name: Committee on Foreign Investment in the United States
nav: Providers
network: true
overview: 'Committee on Foreign Investment in the United States is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CFIUS, Federal Government, Foreign Investment, National Security, and Regulations.


  Committee on Foreign Investment in the United States'' developer surface includes documentation, FAQ, and 7 more developer resources.'
plans:
- name: Committee on Foreign Investment in the United States Plans Pricing
  plan_count: 3
  slug: committee-on-foreign-investment-in-the-united-states-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Committee on Foreign Investment in the United States Rate Limits
  slug: committee-on-foreign-investment-in-the-united-states-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 9.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 62.5
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/committee-on-foreign-investment-in-the-united-states/committee-on-foreign-investment-in-the-united-states-2026-06-20T174816.png
security:
- kind: domain-security
  name: Committee on Foreign Investment in the United States Domain Security
  slug: committee-on-foreign-investment-in-the-united-states-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: committee-on-foreign-investment-in-the-united-states
tags:
- CFIUS
- Federal Government
- Foreign Investment
- National Security
- Regulations
- Treasury
website: https://home.treasury.gov/policy-issues/international/the-committee-on-foreign-investment-in-the-united-states-cfius
---
