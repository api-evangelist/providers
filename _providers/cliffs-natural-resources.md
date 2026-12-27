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
- group: auth
  href: https://artifacts.apis.io/cliffs-natural-resources/security/cliffs-natural-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cliffs-natural-resources-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleveland-cliffs
- group: company
  title: ''
  type: Website
  url: https://www.clevelandcliffs.com
- group: company
  title: ''
  type: Investor Relations
  url: https://www.clevelandcliffs.com/investors
- group: company
  title: ''
  type: Newsroom
  url: https://www.clevelandcliffs.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clevelandcliffs.com/privacy-policy
- group: other
  title: ''
  type: Canonical Profile
  url: https://raw.githubusercontent.com/api-evangelist/cleveland-cliffs/refs/heads/main/apis.yml
- group: company
  title: ''
  type: Blog
  url: https://www.clevelandcliffs.com/news/news-releases/rss
- group: agent
  href: https://artifacts.apis.io/cliffs-natural-resources/llms/cliffs-natural-resources-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cliffs-natural-resources-llms.txt
- group: other
  href: https://artifacts.apis.io/cliffs-natural-resources/privacy/cliffs-natural-resources-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cliffs-natural-resources-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: Cleveland-Cliffs (the current name for Cliffs Natural Resources) runs no developer program at all — developer/api/docs.clevelandcliffs.com do not resolve, the corporate site serves its standard 404 page for every /.well-known/*, /openapi.json and /llms.txt path, and its own "For Suppliers" page routes partners to login-gated web portals (isupplier.cliffssteel.com, cert.cliffssteel.com) and emailed invoices rather than to any documented interface.
  evidence:
  - status: 0
    url: https://developer.clevelandcliffs.com/
  - status: 404
    url: https://www.clevelandcliffs.com/openapi.json
  - status: 404
    url: https://www.clevelandcliffs.com/.well-known/api-catalog
  - status: 404
    url: https://www.clevelandcliffs.com/llms.txt
  - status: 200
    url: https://www.clevelandcliffs.com/doing-business/for-suppliers
  reason: no-developer-program
  state: none
created: '2026-03-23'
description: Cliffs Natural Resources is the legacy corporate name for what is now Cleveland-Cliffs Inc., a major mining and natural resources company that produces iron ore pellets primarily for steelmaking customers in North America. The company was renamed Cleveland-Cliffs in 2017 and the canonical profile lives at the cleveland-cliffs repo. Cliffs Natural Resources / Cleveland-Cliffs does not publish a public developer portal or general-purpose REST API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cliffs-natural-resources.png
layout: provider
modified: '2026-09-05'
name: Cliffs Natural Resources
nav: Providers
network: true
overview: 'Cliffs Natural Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Iron Ore, Manufacturing, Mining, Steel, and Steelmaking.


  Cliffs Natural Resources'' developer surface includes engineering blog and 9 more developer resources.'
press:
- date: ''
  title: Cliffs Natural Resources Inc. Celebrates 170 Years of Mining
  url: https://www.prnewswire.com/news-releases/cliffs-natural-resources-inc-celebrates-170-years-of-mining-300448500.html
- date: ''
  title: 'Cleveland-Cliffs Vs GRAY MEDIA -A: Which is a Better Buy ...'
  url: https://danelfin.com/stocks/CLF-cleveland-cliffs-vs-GTN.A-gray-media-a-compare
- date: ''
  title: Cleveland-Cliffs Reports First-Quarter 2026 Results
  url: https://earningswhispers.com/epsdetails/CLF
- date: ''
  title: Cliffs Natural Resources renames itself Cleveland-Cliffs Inc.
  url: https://www.uppermichiganssource.com/content/news/Cliffs-Natural-Resources-440498943.html
- date: ''
  title: ANNUAL REPORT 2024
  url: https://www.clevelandcliffs.com/investors/sec-filings/annual-reports/content/0000764065-25-000074/0000764065-25-000074.pdf
random_paper: 27
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.8
  provenance: null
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
screenshot: https://apis.io/screenshots/cliffs-natural-resources/cliffs-natural-resources-2026-06-20T174519.png
security:
- kind: domain-security
  name: Cliffs Natural Resources Domain Security
  slug: cliffs-natural-resources-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cliffs-natural-resources
tags:
- Iron Ore
- Manufacturing
- Mining
- Steel
- Steelmaking
website: https://www.clevelandcliffs.com
---
