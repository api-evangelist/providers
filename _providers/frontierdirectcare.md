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
- description: GraphQL API for Frontier Direct services
  name: Frontier Direct API
  slug: frontier-direct-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/frontierdirectcare/conformance/frontierdirectcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontierdirectcare-conformance.yml
- group: other
  href: https://artifacts.apis.io/frontierdirectcare/hosts/frontierdirectcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontierdirectcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontierdirectcare/vendors/frontierdirectcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontierdirectcare-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://api.frontierdirect.com/console
- group: auth
  href: https://artifacts.apis.io/frontierdirectcare/security/frontierdirectcare-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/frontierdirectcare-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/frontierdirectcare/security/frontierdirectcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontierdirectcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontierdirect.com
- group: company
  title: ''
  type: Blog
  url: https://blog.frontierdirect.com
- group: docs
  title: ''
  type: Documentation
  url: https://frontierdirect.com/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frontierdirect.com/privacy-policy
created: '2026-12-02'
description: Frontier Direct is a direct primary care company serving level‑funded and self‑funded employers across the United States. It builds on‑site clinics at no cost to employers, offering employees transparent pricing with no copays, deductibles, or wait times. The company focuses on improving employee health outcomes while reducing overall healthcare expenses for businesses.
image: https://frontierdirect.com/hubfs/Website%20Photos/Featured%20Image%20Size%20(1280%20x%20720%20px)%20-%202026-06-17T140323.255.png
layout: provider
modified: '2026-12-02'
name: Frontier Direct
nav: Providers
network: true
overview: 'Frontier Direct is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Direct Primary Care, Employer Health, Clinics, Specialty Referral Navigation, and Medication Delivery.


  Frontier Direct''s developer surface includes sandbox, engineering blog, documentation, and 7 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 15.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontierdirectcare/frontierdirectcare-2026-12-08T210909.png
security:
- kind: domain-security
  name: Frontier Direct Domain Security
  slug: frontierdirectcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Frontier Direct Trust Center
  slug: frontierdirectcare-trust-center
  summary_line: trust center published
slug: frontierdirectcare
tags:
- Direct Primary Care
- Employer Health
- Clinics
- Specialty Referral Navigation
- Medication Delivery
website: https://frontierdirect.com
---
