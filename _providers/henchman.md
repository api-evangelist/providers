---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.henchman.io
  baseurl_source: spec
  description: Searches a firm's extracted clauses and definitions across its connected contract database, with intelligent ranking by frequency, document type, and metadata, surfaced inside Microsoft Word and Outlo
  name: Henchman Clause and Definition Search
  slug: clause-and-definition-search
- baseURL: https://www.henchman.io
  baseurl_source: spec
  description: Builds and maintains a searchable knowledge layer over a firm's precedent contracts by extracting clauses and definitions into a structured store (the base package plus an optional Dynamic Knowledge a
  name: Henchman Knowledge Base
  slug: knowledge-base
- baseURL: https://www.henchman.io
  baseurl_source: spec
  description: Connects Henchman to document management and storage systems - iManage Cloud and On-Prem, NetDocuments, SharePoint, Microsoft OneDrive, Google Drive, and OpenText eDocs - to extract precedent contract
  name: Henchman Integrations
  slug: integrations
artifact_total: 8
collections:
- collection_type: open
  name: Henchman API
  slug: open-henchman
common:
- group: other
  title: LexisNexis
  type: ParentCompany
  url: https://apis.io/providers/lexisnexis/
- group: auth
  href: https://artifacts.apis.io/henchman/security/henchman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/henchman-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/henchman-io
- group: company
  title: ''
  type: Website
  url: https://www.henchman.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.henchman.io/home
- group: commercial
  href: https://artifacts.apis.io/henchman/plans/henchman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/henchman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/henchman/rate-limits/henchman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/henchman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/henchman/finops/henchman-finops.yml
  title: ''
  type: FinOps
  url: finops/henchman-finops.yml
created: '2026-06-21'
description: Henchman is a legal knowledge and contract-drafting AI platform that surfaces a firm's own past clauses and definitions from its document management system directly inside Microsoft Word, Outlook, and Copilot. It connects to legal DMS platforms (iManage, NetDocuments, SharePoint, OneDrive, Google Drive, OpenText eDocs), extracts and ranks clauses and definitions, and adds a secure multi-LLM AI clause assistant on top. Henchman was acquired by LexisNexis in 2024 and is being integrated into Lexis+ AI and Lexis Create+. Henchman is delivered primarily as add-ins and DMS connectors; it does not publish a public developer API.
finops:
- has_sources: true
  method: generated
  name: Henchman Finops
  primary_unit: ''
  service_category: Legal Technology
  slug: henchman-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/henchman.png
layout: provider
modified: '2026-06-21'
name: Henchman
nav: Providers
network: true
overview: 'Henchman publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Clause and Definition Search, Knowledge Base, and Integrations. Tagged areas include Legal, Legal Tech, Contract Drafting, Clause Search, and Knowledge Management.


  Henchman''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Henchman Plans Pricing
  plan_count: 3
  slug: henchman-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Henchman Rate Limits
  slug: henchman-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 19.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 13.5
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 17.3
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/henchman/henchman-2026-07-25T220957.png
security:
- kind: domain-security
  name: Henchman Domain Security
  slug: henchman-domain-security
  summary_line: DNSSEC · DMARC
slug: henchman
tags:
- Legal
- Legal Tech
- Contract Drafting
- Clause Search
- Knowledge Management
- Artificial Intelligence
website: https://www.henchman.io
---
