---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://www.prgx.com/
- group: company
  title: ''
  type: Blog
  url: https://www.prgx.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.prgx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prgx.com/privacy-statement/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prgx.com/terms-conditions/
- group: agent
  href: https://artifacts.apis.io/lavante/llms/lavante-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lavante-llms.txt
- group: design
  href: https://artifacts.apis.io/lavante/lifecycle/lavante-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lavante-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lavante/conformance/lavante-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lavante-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lavante/well-known/lavante-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lavante-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lavante/security/lavante-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lavante-domain-security.yml
- group: other
  title: ''
  type: Archive
  url: https://web.archive.org/web/2016/http://www.lavante.com/
created: '2026-07-17'
description: Lavante was a SaaS supplier information management (SIM) and profit-recovery company built on its patented Lavante Connect platform. Its products — Lavante SIM, Lavante Recovery and Vendor File Cleanse — cleansed vendor master files, verified addresses and TINs, ran OFAC screening, onboarded suppliers onto the Lavante Supplier Network, and drove dispute resolution and recovery audit across the procure-to-pay (P2P) ecosystem for Fortune 1000 clients in hospitality, retail, entertainment, manufacturing and medical. Lavante was acquired by PRGX Global and its standalone site was retired; www.lavante.com now 302-redirects to www.prgx.com, where the supplier-facing capability lives on as PRGX Supplier Connect. Lavante never published a public API, developer portal, SDKs or API documentation — the Internet Archive holds no api/developer/docs/swagger paths for the domain.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lavante.png
layout: provider
modified: '2026-07-19'
name: Lavante
nav: Providers
network: true
overview: 'Lavante is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Supplier Information Management, Procure-to-Pay, and Accounts Payable.


  Lavante''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 12.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lavante/lavante-2026-07-25T224630.png
security:
- kind: domain-security
  name: Lavante Domain Security
  slug: lavante-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lavante
tags:
- Company
- Software-as-a-Service
- Supplier Information Management
- Procure-to-Pay
- Accounts Payable
- Spend Management
- Recovery Audit
- Vendor Management
- Acquired
- Procurement
website: https://www.prgx.com/
---
