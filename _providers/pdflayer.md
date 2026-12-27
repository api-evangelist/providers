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
- description: REST API for converting HTML content and web page URLs to PDF documents with support for custom page sizes, margins, headers, footers, watermarks, page numbering, and 256-bit HTTPS encryption.
  name: pdflayer API
  slug: pdflayer-api
artifact_total: 5
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apilayer/pdflayer-API/issues
- group: auth
  href: https://artifacts.apis.io/pdflayer/security/pdflayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdflayer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdflayer.com
- group: docs
  title: ''
  type: Documentation
  url: https://pdflayer.com/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/apilayer
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apilayer/pdflayer-API
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apilayer/
- group: company
  title: ''
  type: Blog
  url: https://blog.apilayer.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://pdflayer.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://pdflayer.com/api-status
- group: other
  title: ''
  type: X
  url: https://twitter.com/apilayer/
- group: operate
  title: ''
  type: Contact
  url: https://pdflayer.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://pdflayer.com/faq
- group: commercial
  href: https://artifacts.apis.io/pdflayer/plans/pdflayer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdflayer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pdflayer/rate-limits/pdflayer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pdflayer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pdflayer/finops/pdflayer-finops.yml
  title: ''
  type: FinOps
  url: finops/pdflayer-finops.yml
created: '2026-06-13'
description: pdflayer is a PDF generation REST API by APILayer for converting HTML to PDF and capturing web pages as PDFs. It supports rendering from standard HTTP URLs or raw HTML code, with extensive customization options including custom page sizes, margins, headers, footers, watermarks, and 256-bit encryption. The lightweight RESTful API supports both GET and POST methods and is powered by high-throughput infrastructure capable of processing thousands of requests simultaneously.
finops:
- has_sources: false
  method: generated
  name: pdflayer Finops
  primary_unit: ''
  service_category: ''
  slug: pdflayer-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pdflayer.png
layout: provider
modified: '2026-06-13'
name: pdflayer
nav: Providers
network: true
overview: 'pdflayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, HTML to PDF, Document Generation, Web Capture, and APILayer.


  pdflayer''s developer surface includes documentation, engineering blog, pricing, FAQ, and 12 more developer resources.'
plans:
- name: pdflayer Plans Pricing
  plan_count: 4
  slug: pdflayer-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: pdflayer Rate Limits
  slug: pdflayer-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 26.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 24.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pdflayer/pdflayer-2026-06-20T191518.png
security:
- kind: domain-security
  name: pdflayer Domain Security
  slug: pdflayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pdflayer
tags:
- PDF
- HTML to PDF
- Document Generation
- Web Capture
- APILayer
- PDF Conversion
website: https://pdflayer.com
---
