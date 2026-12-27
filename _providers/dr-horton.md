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
  href: https://artifacts.apis.io/dr-horton/security/dr-horton-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dr-horton-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dr-horton/security/dr-horton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dr-horton-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dr-horton
- group: company
  title: ''
  type: Website
  url: https://www.drhorton.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.drhorton.com
- group: company
  title: ''
  type: Careers
  url: https://www.drhorton.com/careers
- group: operate
  title: ''
  type: ContactUs
  url: https://www.drhorton.com/contact-us-page
- group: company
  title: ''
  type: About
  url: https://www.drhorton.com/who-we-are
- group: other
  title: DHI Mortgage
  type: Subsidiary
  url: https://www.dhimortgage.com
- group: other
  title: DRH Insurance
  type: Subsidiary
  url: https://www.drhortoninsurance.com
created: '2026-03-21'
description: D.R. Horton is the largest homebuilder by volume in the United States, building and selling single-family homes in dozens of states across multiple price points. The company is a Fortune 500 enterprise with affiliated financial services including DHI Mortgage, DHI Title, and DRH Insurance.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dr-horton.png
layout: provider
modified: '2026-04-28'
name: D.R. Horton
nav: Providers
network: true
overview: D.R. Horton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Homebuilder, Real Estate, and Construction.
press:
- date: ''
  title: D.R. Horton Says Wary Buyers Will Continue Demanding ...
  url: https://www.wsj.com/business/earnings/d-r-horton-profit-falls-as-housing-market-remains-stagnant-8aa97f24
- date: ''
  title: D.R. Horton taps Prophetic AI to build more homes
  url: https://www.cnbc.com/2025/11/14/dr-horton-taps-prophetic-ai-to-build-more-homes.html
- date: ''
  title: D.R. Horton, Inc. (DHI) Q2 2026 Earnings Call Transcript
  url: https://seekingalpha.com/article/4892379-d-r-horton-inc-dhi-q2-2026-earnings-call-transcript
- date: ''
  title: 2025 DHI Annual Report
  url: https://investor.drhorton.com/~/media/Files/D/D-R-Horton-IR/documents/quarterly-reports/2025-dhi-annual-report.pdf
- date: ''
  title: Prophetic to Power D.R. Horton's AI-Driven Land ...
  url: https://www.prnewswire.com/news-releases/prophetic-to-power-dr-hortons-ai-driven-land-acquisition-at-national-scale-302610017.html
random_paper: 5
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.06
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
  previous_composite: 5.1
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
screenshot: https://apis.io/screenshots/dr-horton/dr-horton-2026-10-11T184800.png
security:
- kind: domain-security
  name: D.R. Horton Domain Security
  slug: dr-horton-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: D.R. Horton Vulnerability Disclosure
  slug: dr-horton-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dr-horton
tags:
- Fortune 500
- Homebuilder
- Real Estate
- Construction
website: https://www.drhorton.com
---
