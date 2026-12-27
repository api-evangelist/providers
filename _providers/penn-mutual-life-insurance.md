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
  href: https://artifacts.apis.io/penn-mutual-life-insurance/security/penn-mutual-life-insurance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/penn-mutual-life-insurance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/penn-mutual-life-insurance/security/penn-mutual-life-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penn-mutual-life-insurance-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/penn-mutual
- group: company
  title: ''
  type: Website
  url: https://www.pennmutual.com
- group: build
  title: ''
  type: Integrations
  url: https://www.pennmutual.com/integrations
created: '2026-03-24'
description: Penn Mutual Life Insurance is a mutual life insurance company providing life insurance, annuities, and investment products to individuals and businesses. No public APIs have been documented at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/penn-mutual-life-insurance.png
layout: provider
modified: '2026-04-28'
name: Penn Mutual Life Insurance
nav: Providers
network: true
overview: Penn Mutual Life Insurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Life Insurance, Annuities, and Financial Services.
press:
- date: ''
  title: AI Optimism Fuels Global Equity Markets Higher
  url: https://www.pennmutualam.com/market-insights-news/blogs/monday-morning-perspectives/2024-02-26-ai-optimism-fuels-global-equity-markets-higher
- date: ''
  title: Penn Mutual cuts VMware modernization timeline by 25% ...
  url: https://aws.amazon.com/solutions/case-studies/penn-mutual-case-study/
- date: ''
  title: Penn Mutual Unveils Suite of Variable Annuities
  url: https://www.planadviser.com/penn-mutual-unveils-suite-of-variable-annuities/
- date: ''
  title: Penn Mutual Expands Leadership
  url: https://www.prnewswire.com/news-releases/penn-mutual-expands-leadership-302150348.html
- date: ''
  title: 'Future of Life Insurance: AI, Service Innovation & Client ...'
  url: https://www.youtube.com/watch?v=TgrIYJFyZ34
random_paper: 16
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 16.6
      score: 11.0
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.33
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
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/penn-mutual-life-insurance/penn-mutual-life-insurance-2026-06-20T191541.png
security:
- kind: domain-security
  name: Penn Mutual Life Insurance Domain Security
  slug: penn-mutual-life-insurance-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Penn Mutual Life Insurance Vulnerability Disclosure
  slug: penn-mutual-life-insurance-vulnerability-disclosure
  summary_line: no policy recorded
slug: penn-mutual-life-insurance
tags:
- Insurance
- Life Insurance
- Annuities
- Financial Services
website: https://www.pennmutual.com
---
