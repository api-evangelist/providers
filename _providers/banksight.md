---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://banksight.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.bottomline.com/us/digital-banking — a different registrable domain (banksight.com -> bottomline.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/banksight/security/banksight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banksight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://banksight.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/banksight
created: '2026-07-17'
description: BankSight Systems is a cloud banking software company founded in 2015 (San Francisco / Mumbai) that built an intelligent banking CRM and customer engagement platform for community banks, regional banks, and credit unions. The platform consolidated and analyzed customer data on top of Microsoft Azure and the Microsoft Power Platform, running a banking-specific data model with an open integration framework of pre-built connectors to core, LOS, and legacy banking systems, and delivered AI-driven "Next Best Conversation" recommendations to bankers and wealth managers. BankSight was acquired by Bottomline Technologies; its product now lives inside Bottomline's Commercial Digital Banking platform, and banksight.com 301-redirects to bottomline.com. This profile was surfaced as a Bloomberg Beta portfolio company (since exited) and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/banksight.png
layout: provider
modified: '2026-07-18'
name: Banksight
nav: Providers
network: true
overview: Banksight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, CRM, and Customer Engagement.
random_paper: 35
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.03
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.0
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
screenshot: https://apis.io/screenshots/banksight/banksight-2026-07-25T202348.png
security:
- kind: domain-security
  name: Banksight Domain Security
  slug: banksight-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: banksight
tags:
- Company
- Banking
- Financial Services
- CRM
- Customer Engagement
- Digital Banking
- Fintech
- Cloud
website: https://banksight.com
---
