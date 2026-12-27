---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.bnymellon.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.bny.com/corporate/global/en.html — a different registrable domain (bnymellon.com -> bny.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/bank-of-new-york/security/bank-of-new-york-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-new-york-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bnyglobal
- group: company
  title: BNY Mellon (successor)
  type: Website
  url: https://www.bnymellon.com/
- group: company
  title: BNY Developer Marketplace
  type: Website
  url: https://developer.bny.com/app/
created: '2026-03-21'
description: The Bank of New York was one of the oldest banks in the United States, founded in 1784. In 2007, it merged with Mellon Financial Corporation to form BNY Mellon (Bank of New York Mellon Corporation), which now operates as a global investments company providing asset servicing, treasury services, and wealth management. See the bank-of-new-york-mellon repository for current API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-of-new-york.png
layout: provider
modified: '2026-04-21'
name: Bank of New York
nav: Providers
network: true
overview: Bank of New York is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Finance, Historical, and Institutional Banking.
random_paper: 23
score:
  band: minimal
  composite: 1.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.14
  coverage:
    artifact_dirs: 4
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
    operational_transparency: 0.0
  previous_composite: 1.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bank-of-new-york/bank-of-new-york-2026-06-20T172954.png
security:
- kind: domain-security
  name: Bank of New York Domain Security
  slug: bank-of-new-york-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bank-of-new-york
tags:
- Banking
- Finance
- Historical
- Institutional Banking
website: https://www.bnymellon.com/
---
