---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/stampli/security/stampli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stampli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stampli.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stampli
- group: build
  title: ''
  type: Integrations
  url: https://www.stampli.com/stampli-integrations/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stampli.com/accounting-systems-erps/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stampli.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.stampli.com/blog/feed/
created: '2026-07-03'
description: Stampli is an AI-driven accounts payable and procure-to-pay automation platform (invoice capture, coding, approvals, vendor management, payments, and corporate cards) that stays aligned to a company's ERP as the system of record. Stampli does NOT publish a public, self-serve developer API or developer portal. What Stampli markets as its "API" is a set of pre-built, in-house cloud-to-cloud ERP integrations (plus on-premises "Bridge" connectors and file-based sync) that Stampli operates on the customer's behalf to sync master data - invoices, vendors, purchase orders, GL accounts, locations/entities, and approvals - between Stampli and 70+ ERPs such as NetSuite, Sage Intacct, QuickBooks, Microsoft Dynamics, SAP, Oracle, and Acumatica. Access is gated behind a sales/onboarding relationship; there is no documented public REST/GraphQL/WebSocket surface, no self-service authentication, no OpenAPI reference, and no published developer documentation as of this catalog entry. Integrations
  are configured by Stampli during onboarding rather than by third-party developers against an open API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stampli.png
layout: provider
modified: '2026-07-03'
name: Stampli
nav: Providers
network: true
overview: 'Stampli is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounts Payable, AP Automation, Procure-to-Pay, Invoice Management, and Vendor Management.


  Stampli''s developer surface includes documentation, pricing, engineering blog, and 4 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stampli/stampli-2026-09-02T160731.png
security:
- kind: domain-security
  name: Stampli Domain Security
  slug: stampli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stampli
tags:
- Accounts Payable
- AP Automation
- Procure-to-Pay
- Invoice Management
- Vendor Management
- ERP Integration
- Fintech
- Gated API
- Procurement
website: https://www.stampli.com
---
