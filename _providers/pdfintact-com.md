---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/pdfintact-com/plans/pdfintact-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdfintact-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pdfintact-com/llms/pdfintact-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfintact-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pdfintact-com/well-known/pdfintact-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdfintact-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdfintact-com/hosts/pdfintact-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfintact-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfintact-com/vendors/pdfintact-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfintact-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://pdfintact.com/plans/
- group: auth
  href: https://artifacts.apis.io/pdfintact-com/security/pdfintact-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfintact-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdfintact.com/
- group: docs
  title: ''
  type: Documentation
  url: https://en.pdfintact.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://en.pdfintact.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.pdfintact.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://en.pdfintact.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.pdfintact.com/mcp
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://en.pdfintact.com/mcp
  - status: null
    url: https://mcp.pdfintact.com/mcp
  - status: null
    url: https://pdfintact.com/mcp
  - status: null
    url: https://ar.pdfintact.com/mcp
  - status: 200
    url: https://pdfintact.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PDFIntact provides an online service that extracts text, tables, formulas, and charts from PDF documents, delivering the results in editable formats such as Excel, Word, Markdown, or JSON. The platform supports multiple languages and offers a free check to see if a PDF can be processed cleanly. It is aimed at users needing accurate data extraction from PDFs for analysis, reporting, or integration into other workflows.
image: https://pdfintact.com/og.png
layout: provider
modified: '2026-11-20'
name: PDFIntact
nav: Providers
network: true
overview: 'PDFIntact is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Extraction, PDF, Text Mining, API Service, and Multilingual.


  PDFIntact''s developer surface includes pricing, documentation, engineering blog, API reference, and 9 more developer resources.'
plans:
- name: PDFIntact Plans Pricing
  plan_count: 3
  slug: pdfintact-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PDFIntact Domain Security
  slug: pdfintact-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pdfintact-com
tags:
- Data Extraction
- PDF
- Text Mining
- API Service
- Multilingual
website: https://pdfintact.com/
---
