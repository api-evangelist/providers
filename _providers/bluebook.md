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
  href: https://artifacts.apis.io/bluebook/security/bluebook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluebook-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bluebook/llms/bluebook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluebook-llms.txt
- group: company
  title: ''
  type: Website
  url: https://getbluebook.com
- group: company
  title: ''
  type: Careers
  url: https://bluebookhq.notion.site/Work-at-Bluebook-19239a61927080c882a5caf3549965bc
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/bluebook-2eaf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/get-bluebook
- group: company
  title: ''
  type: Twitter
  url: https://x.com/bluebookhq
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/bluebook
created: '2026-07-17'
description: 'Bluebook is a Stockholm, Sweden based software company building AI agents for accounting firms, accountants, and CFOs. The platform automates accounting workflows — reconciliations, accruals, accounts payable and receivable, month-end close, reporting, and accounting research — with the stated goal of a "zero-day close", and integrates with the general ledgers firms already run on, notably QuickBooks and NetSuite. The product surface is organized around Background Agents, Checklists (tasks, delegation, human-in-the-loop approvals, month-end close), and an Assistant covering FP&A, flux analysis, and accounting research. Founded in 2024 by Philip Andersson (CEO), Jonathan Andersson (COO), and Filip Stål (CTO), Bluebook went through Y Combinator (Winter 2025) and raised a $3M pre-seed led by EQT Ventures with participation from Y Combinator and angel investors from Affirm, OpenAI, and ElevenLabs. Bluebook is a product company, not an API provider: as of this enrichment pass it
  publishes no public developer program, API documentation, machine-readable specification, or SDKs.'
image: https://framerusercontent.com/images/FezgjIHDeY9FbaDMWznCpKZHo74.jpg
layout: provider
modified: '2026-07-20'
name: Bluebook
nav: Providers
network: true
overview: Bluebook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, Artificial Intelligence, and AI Agents.
random_paper: 11
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 5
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluebook/bluebook-2026-10-11T183735.png
security:
- kind: domain-security
  name: Bluebook Domain Security
  slug: bluebook-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bluebook
tags:
- Company
- Fintech
- Accounting
- Artificial Intelligence
- AI Agents
- Financial Close
- Bookkeeping
- Sweden
website: https://getbluebook.com
---
