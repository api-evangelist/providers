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
  href: https://artifacts.apis.io/hca-healthcare/security/hca-healthcare-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hca-healthcare-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hca-healthcare/security/hca-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hca-healthcare-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HCA-Healthcare
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hca-holdings-inc
- group: company
  title: ''
  type: Website
  url: https://hcahealthcare.com/
- group: start
  title: ''
  type: Patient Portal
  url: https://myhealthone.com/
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.hcahealthcare.com/
- group: company
  title: ''
  type: Newsroom
  url: https://hcahealthcare.com/about/newsroom/
- group: other
  title: ''
  type: Related
  url: https://raw.githubusercontent.com/api-evangelist/hca-healthcare/refs/heads/main/apis.yml
created: '2025-08-19'
description: HCA Healthcare (formerly HCA Holdings) is one of the largest for-profit operators of healthcare facilities in the world, operating hospitals, surgery centers, freestanding emergency rooms, and urgent care centers. The company was named HCA Holdings until May 2017. No public developer portal or production APIs are advertised.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hca-holdings.png
layout: provider
modified: '2026-04-28'
name: HCA Healthcare
nav: Providers
network: true
overview: HCA Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Hospitals, Medical, Health Systems, and Fortune 100.
press:
- date: ''
  title: HCA Healthcare Reports First Quarter 2026 Results
  url: https://www.earningswhispers.com/d/hca
- date: ''
  title: 'Forbes Earnings Preview: HCA Holdings'
  url: https://www.forbes.com/sites/narrativescience/2011/10/28/forbes-earnings-preview-hca-holdings/
- date: ''
  title: HCA Healthcare (HCA)
  url: https://www.trefis.com/data/companies/HCA
- date: ''
  title: 'Earnings call transcript: HCA Holdings exceeds Q4 EPS ...'
  url: https://www.investing.com/news/transcripts/earnings-call-transcript-hca-holdings-exceeds-q4-eps-forecasts-stock-rises-93CH-4480239
- date: ''
  title: HCA HCA Healthcare, Inc. Stock Price & Overview
  url: https://seekingalpha.com/symbol/HCA
random_paper: 26
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 6.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 8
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
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hca-healthcare/hca-holdings-2026-06-20T182547.png
security:
- kind: domain-security
  name: HCA Healthcare Domain Security
  slug: hca-healthcare-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: HCA Healthcare Vulnerability Disclosure
  slug: hca-healthcare-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hca-healthcare
tags:
- Healthcare
- Hospitals
- Medical
- Health Systems
- Fortune 100
- Patient Care
website: https://hcahealthcare.com/
---
