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
  href: https://artifacts.apis.io/hokan/security/hokan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hokan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hkn.jp/
- group: other
  title: Corporate Site
  type: Company
  url: https://www.corp.hkn.jp/
- group: start
  title: Login
  type: Login
  url: https://login.hkn.jp/
- group: operate
  title: Contact
  type: Support
  url: https://hkn.jp/contact/
- group: company
  title: News
  type: Blog
  url: https://hkn.jp/news/
- group: company
  title: note
  type: Blog
  url: https://note.com/hokan_inc/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.corp.hkn.jp/privacy-policy
- group: auth
  title: Information Security Policy
  type: Security
  url: https://www.corp.hkn.jp/info-security
- group: other
  title: X (Twitter)
  type: X
  url: https://x.com/HokanGroup
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/hkn.jp/about
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/hokan_official
- group: auth
  href: https://artifacts.apis.io/hokan/security/hokan-domain-security.yml
  title: Domain Security Probe
  type: DomainSecurity
  url: security/hokan-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hokan/llms/hokan-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/hokan-llms.txt
- group: other
  href: https://artifacts.apis.io/hokan/privacy/hokan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hokan-privacy-policy.yml
created: '2026-07-17'
description: Hokan, Inc. (株式会社hokan) is a Japanese InsurTech company that builds hokan®, a cloud-based customer and contract management (CRM) system for insurance agencies and brokerages. The platform consolidates customer and policy information, digitizes proposal and activity workflows, and adds modules for intent capture (意向把握), case management (案件管理), dashboards, accounting/cashiering (出納), and staff management (People). It targets paperless operations, stronger audit and compliance controls, renewal and aftercare tracking, and mobile access for agents. Customers include Orix Life, ANA, Sekisui, and other Japanese insurers and agencies. Hokan is backed by 500 Global. The company exposes API-based website integration for its product but does not publish a public developer portal, OpenAPI, or SDK; this profile is maintained in the API Evangelist network as a company record.
image: https://hkn.jp/wp-content/uploads/2024/05/hkn_ogm-1.jpg
layout: provider
modified: '2026-07-19'
name: Hokan
nav: Providers
network: true
overview: 'Hokan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, CRM, and Software-as-a-Service.


  Hokan''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 16.6
      score: 9.3
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hokan/hokan-2026-07-25T221315.png
security:
- kind: domain-security
  name: Hokan Domain Security
  slug: hokan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hokan
tags:
- Company
- Insurtech
- Insurance
- CRM
- Software-as-a-Service
- Japan
- Insurance Agency
website: https://hkn.jp/
---
