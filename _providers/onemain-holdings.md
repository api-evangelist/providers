---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/onemain-holdings/security/onemain-holdings-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onemain-holdings-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onemain-holdings/security/onemain-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onemain-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/onemain
- group: company
  title: ''
  type: Website
  url: https://www.onemainfinancial.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.onemainfinancial.com
- group: company
  title: ''
  type: Careers
  url: https://www.onemainfinancial.com/careers
created: '2026-03-24'
description: OneMain Holdings is a leading provider of personal installment loans to nonprime consumers in the United States, with branches across multiple states. No public APIs are documented at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onemain-holdings.png
layout: provider
modified: '2026-04-28'
name: OneMain Holdings
nav: Providers
network: true
overview: OneMain Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Personal Loans, Consumer Finance, Lending, and Fortune 1000.
press:
- date: ''
  title: Pagaya Announces New Lending Partnership with ...
  url: https://investor.pagaya.com/news-releases/news-release-details/pagaya-announces-new-lending-partnership-onemain-financial
- date: ''
  title: 'OneMain Holdings: A 7.2% Yielder With Ample Margin Of ...'
  url: https://seekingalpha.com/article/4896605-onemain-holdings-7-percent-yielder-with-ample-margin-of-safety
- date: ''
  title: OneMain Financial Expands Commitment to ...
  url: https://www.prnewswire.com/news-releases/onemain-financial-expands-commitment-to-financial-education-credit-worthy-curriculum-will-reach-2-000-high-schools-annually-through-2029--302540016.html
- date: ''
  title: OneMain Holdings Inc. to Release Fourth Quarter Earnings and ...
  url: https://www.sahmcapital.com/news/content/onemain-holdings-inc-to-release-fourth-quarter-earnings-and-host-conference-call-2026-01-15
- date: ''
  title: OneMain 2026 proxy outlines pay, buybacks, proposals
  url: https://www.stocktitan.net/sec-filings/OMF/def-14a-one-main-holdings-inc-definitive-proxy-statement-b56119e0ab68.html
random_paper: 4
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 5.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.77
  coverage:
    artifact_dirs: 6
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
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onemain-holdings/onemain-holdings-2026-10-11T111916.png
security:
- kind: domain-security
  name: OneMain Holdings Domain Security
  slug: onemain-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OneMain Holdings Vulnerability Disclosure
  slug: onemain-holdings-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: onemain-holdings
tags:
- Financial Services
- Personal Loans
- Consumer Finance
- Lending
- Fortune 1000
website: https://www.onemainfinancial.com
---
