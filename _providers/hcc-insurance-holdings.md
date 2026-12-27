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
  href: https://artifacts.apis.io/hcc-insurance-holdings/security/hcc-insurance-holdings-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hcc-insurance-holdings-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hcc-insurance-holdings/security/hcc-insurance-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hcc-insurance-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hcc-insurance-holdings-inc
- group: company
  title: ''
  type: Website
  url: https://www.tmhcc.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.tokiomarinehd.com
created: '2024-12-03'
description: HCC Insurance Holdings was a leading specialty insurance group with offices in the United States, the United Kingdom, Spain, and Ireland. It was acquired by Tokio Marine in 2015 and now operates as Tokio Marine HCC, providing more than 100 classes of specialty insurance products in approximately 180 countries.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hcc-insurance-holdings.png
layout: provider
modified: '2026-04-28'
name: HCC Insurance Holdings
nav: Providers
network: true
overview: HCC Insurance Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Specialty Insurance, and Financial Services.
press:
- date: ''
  title: 2025 Trends in the Stop Loss Market
  url: https://www.tmhcc.com/en-us/news-and-articles/thought-leadership/jay-ritchie-current-stop-loss-market-trends
- date: ''
  title: Growing with Confidence - May 2026
  url: https://www.linkedin.com/pulse/growing-confidence-may-2026-tokiomarinehcc-8cwqe
- date: ''
  title: Tokio Marine HCC Announces Strategic Collaboration with ...
  url: https://finance.yahoo.com/news/tokio-marine-hcc-announces-strategic-140000151.html
- date: ''
  title: Tokio Marine HCC announces strategic collaboration...
  url: https://www.publicnow.com/view/FC9C7CD2109A9D516265B05926996D702DEA7F9E?1766073024
- date: ''
  title: Tokio Marine to buy HCC Insurance for $7.5 billion
  url: https://www.reuters.com/article/business/tokio-marine-to-buy-hcc-insurance-for-75-billion-idUSKBN0OQ0KU/
random_paper: 16
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 16.6
      score: 13.0
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.63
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
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hcc-insurance-holdings/hcc-insurance-holdings-2026-06-20T182549.png
security:
- kind: domain-security
  name: HCC Insurance Holdings Domain Security
  slug: hcc-insurance-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HCC Insurance Holdings Vulnerability Disclosure
  slug: hcc-insurance-holdings-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hcc-insurance-holdings
tags:
- Insurance
- Specialty Insurance
- Financial Services
website: https://www.tmhcc.com
---
