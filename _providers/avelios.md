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
api_count: 1
apis:
- description: GraphQL API for Avelios platform
  name: Avelios GraphQL API
  slug: avelios-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/avelios/llms/avelios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avelios-llms.txt
- group: auth
  href: https://artifacts.apis.io/avelios/well-known/avelios-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/avelios-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/avelios/well-known/avelios-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avelios-well-known.yml
- group: other
  href: https://artifacts.apis.io/avelios/hosts/avelios-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avelios-hosts.yml
- group: other
  href: https://artifacts.apis.io/avelios/vendors/avelios-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avelios-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.avelios.com/
- group: auth
  href: https://artifacts.apis.io/avelios/security/avelios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avelios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avelios.com/en
- group: operate
  title: ''
  type: Support
  url: https://www.avelios.com/en/contact
- group: company
  title: ''
  type: Blog
  url: https://www.avelios.com/en/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avelios.com/en/imprint
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avelios.com/en/data-protection
- group: other
  href: https://artifacts.apis.io/avelios/privacy/avelios-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avelios-privacy-policy.yml
created: '2026-09-26'
description: Avelios Medical provides a modular, data‑driven clinic platform that integrates digital treatment documentation, AI‑powered analytics, and automated administrative processes. Their operating system enables intelligent patient care across hospitals and clinics, offering SaaS solutions for digital infrastructure, treatment planning, and big‑data research. Founded to transform healthcare delivery, Avelios combines innovative software with a focus on data security and regulatory compliance, serving the European market and expanding globally.
layout: provider
modified: '2026-09-26'
name: Avelios
nav: Providers
network: true
overview: 'Avelios is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Software-as-a-Service, Digital Health, and Artificial Intelligence.


  Avelios'' developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 80.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 16.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avelios/avelios-2026-10-11T101116.png
security:
- kind: domain-security
  name: Avelios Domain Security
  slug: avelios-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: avelios
tags:
- Company
- Healthcare
- Software-as-a-Service
- Digital Health
- Artificial Intelligence
- Europe
website: https://www.avelios.com/en
---
