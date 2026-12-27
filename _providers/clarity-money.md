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
  href: https://artifacts.apis.io/clarity-money/security/clarity-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarity-money-domain-security.yml
- group: other
  title: Goldman Sachs
  type: ParentCompany
  url: https://apis.io/providers/goldman-sachs/
- group: company
  title: ''
  type: Website
  url: https://claritymoney.com/
created: '2026-07-17'
description: Clarity Money was a personal-finance and money-management mobile app founded in 2016 by Adam Dell (Oath Holdings / Dell family) that used data-driven analysis to help consumers track spending, cancel unwanted subscriptions, negotiate bills, move savings, and manage budgets. It was acquired by Goldman Sachs in 2018 and folded into the Marcus by Goldman Sachs consumer platform; the standalone Clarity Money app was subsequently discontinued. The company was surfaced as a portfolio company of Bessemer Venture Partners and added to the API Evangelist network as an enrichment lead. No public developer program, API, documentation, or developer portal was ever published, and the claritymoney.com domain no longer resolves to a live site (held by Goldman Sachs registrar CSC).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clarity-money.png
layout: provider
modified: '2026-07-18'
name: Clarity Money
nav: Providers
network: true
overview: Clarity Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Financial Management, and Budgeting.
random_paper: 37
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clarity Money Domain Security
  slug: clarity-money-domain-security
  summary_line: DMARC
slug: clarity-money
tags:
- Company
- Fintech
- Personal Finance
- Financial Management
- Budgeting
- Consumer Banking
- Acquired
- Defunct
website: https://claritymoney.com/
---
