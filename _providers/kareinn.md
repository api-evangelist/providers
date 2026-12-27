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
  href: https://artifacts.apis.io/kareinn/security/kareinn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kareinn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kareinn.com
- group: company
  title: ''
  type: Blog
  url: https://kareinn.com/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://kareinn.com/how-much-does-care-planning-software-cost/
- group: start
  title: ''
  type: SignUp
  url: https://kareinn.com/book-a-demo/
- group: start
  title: ''
  type: Login
  url: https://app.kareinn.com
- group: operate
  title: ''
  type: Support
  url: https://kareinn.com/why-kareinn/kareinn-training-centre/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kareinn.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kareinn.com/wp-content/uploads/2020/07/KareInn-Privacy-Policy-2019.pdf
- group: commercial
  href: https://artifacts.apis.io/kareinn/terms/kareinn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kareinn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kareinn/privacy/kareinn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kareinn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kareinn/eligibility/kareinn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kareinn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kareinn/ai-preferences/kareinn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kareinn-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kareinn/data-license/kareinn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kareinn-data-license.yml
created: '2026-07-17'
description: KareInn is a UK-based digital care management and care-home planning software provider whose cloud platform helps residential and nursing care providers streamline operations, evidence CQC compliance, and improve resident care. The product suite spans a care-management dashboard with occupancy and management reporting, a customizable care-plan builder, clinical policy and procedure workflows, care-delivery task assignment and monitoring, pre-admissions and occupancy pipeline management, event and incident tracking, and a resident and family engagement portal. KareInn integrates with partner systems including Civica/Coldharbour income processing, Camscope electronic medication management, and Ally Cares acoustic monitoring, and is positioned as an NHS assured supplier. This profile was added to the API Evangelist network as a Seedcamp portfolio lead; KareInn does not currently publish a public developer API, developer portal, OpenAPI definition, SDKs, or a machine-readable discovery
  surface — the artifacts below capture its public product, commercial, and policy pages only.
image: https://kareinn.com/wp-content/uploads/2023/02/KareInn-become-NHS-Assured-Supplier.png
layout: provider
modified: '2026-07-19'
name: KareInn
nav: Providers
network: true
overview: 'KareInn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Care Homes, Digital Care Planning, Care Management, and Health.


  KareInn''s developer surface includes engineering blog, pricing, signup flow, support, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kareinn/kareinn-2026-07-25T223507.png
security:
- kind: domain-security
  name: KareInn Domain Security
  slug: kareinn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kareinn
tags:
- Company
- Care Homes
- Digital Care Planning
- Care Management
- Health
- Social Care
- CQC Compliance
- Software-as-a-Service
- United Kingdom
website: https://kareinn.com
---
