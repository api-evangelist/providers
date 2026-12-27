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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/leggett-and-platt/hosts/leggett-and-platt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/leggett-and-platt-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leggett.com/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://leggett.com/blog
- group: auth
  href: https://artifacts.apis.io/leggett-and-platt/security/leggett-and-platt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leggett-and-platt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leggett.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.leggett.com
- group: build
  title: ''
  type: Integrations
  url: https://leggett.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://leggett.com/llms.txt
coverage:
  checked: '2026-12-23'
  detail: No public developer documentation or machine-readable API contract was found on leggett.com.
  evidence:
  - status: 200
    url: https://leggett.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: Leggett and Platt is a diversified manufacturer that designs and produces engineered components and products found in many homes, offices, vehicles, and aircraft, including bedding components, automotive seating, hydraulic cylinders, and aerospace tube assemblies. No public REST APIs or developer portal have been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leggett-and-platt.png
layout: provider
modified: '2026-10-06'
name: Leggett and Platt
nav: Providers
network: true
overview: 'Leggett and Platt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Bedding Components, Automotive Seating, Aerospace, and Fortune 500.


  Leggett and Platt''s developer surface includes engineering blog and 7 more developer resources.'
press:
- date: ''
  title: Somnigroup International, the World's Leading Bedding ...
  url: https://www.prnewswire.com/news-releases/somnigroup-international-the-worlds-leading-bedding-company-to-acquire-leggett--platt-a-diversified-component-manufacturer-and-key-somnigroup-supplier-in-an-all-stock-transaction-302740344.html
- date: ''
  title: Leggett & Platt Q1 sales fall, Somnigroup deal set
  url: https://www.stocktitan.net/sec-filings/LEG/10-q-leggett-platt-inc-quarterly-earnings-report-3bb186bdf706.html
- date: ''
  title: Leggett & Platt Closes the Sale of its Aerospace Products Group
  url: https://leggett.gcs-web.com/node/63526/pdf
- date: ''
  title: 2024 ANNUAL REPORT
  url: https://leggett.com/document/load/2024-annual-report.pdf
- date: ''
  title: Somnigroup to Acquire Leggett & Platt for $2.5 Billion | News
  url: https://www.clearygottlieb.com/news-and-insights/news-listing/somnigroup-to-acquire-leggett-and-platt
random_paper: 14
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leggett-and-platt/leggett-and-platt-2026-06-20T184410.png
security:
- kind: domain-security
  name: Leggett and Platt Domain Security
  slug: leggett-and-platt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leggett-and-platt
tags:
- Manufacturing
- Bedding Components
- Automotive Seating
- Aerospace
- Fortune 500
website: https://leggett.com
---
