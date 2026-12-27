---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: /
  baseurl_source: declared
  description: The Conversions API from PDF to MD — 3 operation(s) for conversions.
  name: PDF to MD Conversions API
  slug: pdf-to-md-app-conversions-api
- baseURL: /
  baseurl_source: declared
  description: The Uploads API from PDF to MD — 1 operation(s) for uploads.
  name: PDF to MD Uploads API
  slug: pdf-to-md-app-uploads-api
- baseURL: /
  baseurl_source: declared
  description: The Usage API from PDF to MD — 1 operation(s) for usage.
  name: PDF to MD Usage API
  slug: pdf-to-md-app-usage-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/pdf-to-md-app/capabilities/pdf-to-md-app-capability-edges.yml
  title: PDF to MD Business Capability Map
  type: CapabilityMap
  url: capabilities/pdf-to-md-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pdf-to-md-app/plans/pdf-to-md-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdf-to-md-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pdf-to-md-app/data-model/pdf-to-md-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pdf-to-md-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/pdf-to-md-app/errors/pdf-to-md-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pdf-to-md-app-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/pdf-to-md-app/llms/pdf-to-md-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdf-to-md-app-llms.txt
- group: other
  href: https://artifacts.apis.io/pdf-to-md-app/hosts/pdf-to-md-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdf-to-md-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdf-to-md-app/vendors/pdf-to-md-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdf-to-md-app-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://pdf-to-md.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/pdf-to-md-app/security/pdf-to-md-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdf-to-md-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdf-to-md.app/
- group: docs
  title: ''
  type: Documentation
  url: https://pdf-to-md.app/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://pdf-to-md.app/pricing
- group: docs
  title: ''
  type: Guides
  url: https://pdf-to-md.app/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdf-to-md.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdf-to-md.app/terms
- group: operate
  title: ''
  type: Contact
  url: https://pdf-to-md.app/contact
created: '2026-11-20'
description: PDF to MD provides a free online and local tool to convert PDF documents into Markdown format, supporting both plain text PDFs and scanned PDFs with OCR. Users can process files up to 50 MB and 500 pages locally in the browser, or use cloud OCR for higher accuracy on scans, tables, formulas, and multilingual content. The service offers tiered plans with additional OCR credits and batch processing capabilities, and integrates via an API for automated workflows.
image: https://pdf-to-md.app/og-pdf-to-md.png
layout: provider
modified: '2026-11-20'
name: PDF to MD
nav: Providers
network: true
overview: 'PDF to MD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Conversions API, Uploads API, and Usage API. Tagged areas include PDF, Conversion, Markdown, OCR, and Automation.


  PDF to MD''s developer surface includes API reference, documentation, pricing, and 13 more developer resources.'
plans:
- name: PDF to MD Plans Pricing
  plan_count: 4
  slug: pdf-to-md-app-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 51.7
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PDF to MD Domain Security
  slug: pdf-to-md-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pdf-to-md-app
tags:
- PDF
- Conversion
- Markdown
- OCR
- Automation
website: https://pdf-to-md.app/
---
