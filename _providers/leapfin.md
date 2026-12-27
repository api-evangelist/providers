---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
api_count: 6
apis:
- description: 'The Leap Connect API is Leapfin''s documented programmatic ingestion surface. Developers push transactional data - typically in batch on a nightly cadence - into Leapfin''s ingestion services, where it '
  name: Leapfin Leap Connect Data Ingestion API
  slug: leapfin-data-ingestion-api
- description: Modeled surface for Leapfin Financial Records - the unified accounting-ready schema that ingested billing, payment, and warehouse data is normalized into, with links tracing every transaction across t
  name: Leapfin Financial Records API
  provenance: modeled
  slug: leapfin-financial-records-api
- description: Modeled surface for Leapfin's automated revenue recognition - templated ASC 606 and IFRS revenue rules applied across large volumes of Financial Records to control accounting consistency and complianc
  name: Leapfin Revenue Recognition API
  provenance: modeled
  slug: leapfin-revenue-recognition-api
- description: 'Modeled surface for Leapfin journal-entry generation - balanced, GL-ready entries produced for each revenue recognition activity and delivered to ERPs such as NetSuite. Presented as a logical API for '
  name: Leapfin Journal Entries API
  provenance: modeled
  slug: leapfin-journal-entries-api
- description: Modeled surface for Leapfin reporting - consolidated revenue reports and month-over-month views drillable to the individual transaction, plus natural-language exploration via the Luca AI agent. Surfac
  name: Leapfin Reports API
  provenance: modeled
  slug: leapfin-reports-api
- description: Modeled surface for Leapfin webhooks - event notifications referenced on Leapfin's developer portal and third-party API trackers. Exact event types and payloads are on the gated docs portal; modeled h
  name: Leapfin Webhooks API
  slug: leapfin-webhooks-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/leapfin/security/leapfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leapfin-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leapfin
- group: company
  title: ''
  type: Website
  url: https://www.leapfin.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.leapfin.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.leapfin.com/
- group: commercial
  href: https://artifacts.apis.io/leapfin/plans/leapfin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leapfin-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.leapfin.com/blog
created: '2026-07-11'
description: Leapfin is an AI-powered financial data platform for record-to-report and automated revenue recognition. It ingests transactional data from billing systems, payment processors, and data warehouses, standardizes it into a unified Financial Records schema, applies templated GAAP, SOX, IFRS, and ASC 606 revenue rules, and produces audit-ready journal entries and revenue reports that post to ERPs such as NetSuite. Programmatic data ingestion is available through the Leap Connect API (released March 2024); the platform also offers Luca, a native AI agent for exploring and reporting on revenue data. Leapfin is enterprise SaaS - the developer reference is on a partner/login-gated documentation portal, so the API surface below is modeled from Leapfin's public product and help-center material rather than fully reproduced endpoint-by-endpoint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leapfin.png
layout: provider
modified: '2026-07-11'
name: Leapfin
nav: Providers
network: true
overview: 'Leapfin is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue Recognition, ASC 606, Financial Automation, Accounting, and Revenue Accounting.


  Leapfin''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
plans:
- name: Leapfin Plans Pricing
  plan_count: 1
  slug: leapfin-plans-pricing
random_paper: 15
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leapfin/leapfin-2026-07-25T224808.png
security:
- kind: domain-security
  name: Leapfin Domain Security
  slug: leapfin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leapfin
tags:
- Revenue Recognition
- ASC 606
- Financial Automation
- Accounting
- Revenue Accounting
- Record-to-Report
- Journal Entries
- Data Ingestion
website: https://www.leapfin.com
---
