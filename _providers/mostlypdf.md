---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Run any MostlyPDF tool programmatically via a single POST endpoint.
  name: MostlyPDF API
  slug: mostlypdf-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/mostlypdf/well-known/mostlypdf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mostlypdf-security.txt
- group: auth
  href: https://artifacts.apis.io/mostlypdf/well-known/mostlypdf-mostly-pdf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mostlypdf-mostly-pdf-security.txt
- group: agent
  href: https://artifacts.apis.io/mostlypdf/well-known/mostlypdf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mostlypdf-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mostlypdf/authentication/mostlypdf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mostlypdf-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mostlypdf/llms/mostlypdf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mostlypdf-llms.txt
- group: other
  href: https://artifacts.apis.io/mostlypdf/hosts/mostlypdf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mostlypdf-hosts.yml
- group: other
  href: https://artifacts.apis.io/mostlypdf/vendors/mostlypdf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mostlypdf-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://mostlypdf.com/blog
- group: auth
  href: https://artifacts.apis.io/mostlypdf/security/mostlypdf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mostlypdf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mostlypdf.com
- group: docs
  title: ''
  type: Documentation
  url: https://mostlypdf.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mostlypdf.com/docs
- group: operate
  title: ''
  type: Support
  url: https://mostlypdf.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mostlypdf.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mostlypdf.com/legal/privacy
- group: other
  title: ''
  type: SignIn
  url: https://mostlypdf.com/signin
- group: commercial
  href: https://artifacts.apis.io/mostlypdf/terms/mostlypdf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mostlypdf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mostlypdf/privacy/mostlypdf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mostlypdf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mostlypdf/eligibility/mostlypdf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mostlypdf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mostlypdf/ai-preferences/mostlypdf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mostlypdf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mostlypdf/data-license/mostlypdf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mostlypdf-data-license.yml
created: '2026-10-02'
description: MostlyPDF provides a free online suite of PDF tools and a flat‑priced API that consolidates 38 PDF operations—merge, split, compress, OCR, conversion and more—into a single endpoint. Users can process files via base64 payloads with a bearer token, enabling automation of everyday document workflows without per‑operation credit weighting. The service is offered by Mostly Tiny Ltd and includes a free plan with no sign‑up, watermark, or daily limits.
image: https://mostlypdf.com/og.png
layout: provider
modified: '2026-10-02'
name: MostlyPDF
nav: Providers
network: true
overview: 'MostlyPDF is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PDF, and Automation.


  MostlyPDF''s developer surface includes authentication, engineering blog, documentation, API reference, support, and 16 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 22.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 22.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mostlypdf/mostlypdf-2026-10-11T111252.png
security:
- kind: authentication
  name: MostlyPDF Authentication
  slug: mostlypdf-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MostlyPDF Domain Security
  slug: mostlypdf-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mostlypdf
tags:
- Company
- PDF
- Automation
website: https://mostlypdf.com
---
