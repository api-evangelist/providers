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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/almanac-health/security/almanac-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/almanac-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://almanac.chat/
- group: start
  title: ''
  type: SignUp
  url: https://almanac.chat/login
- group: start
  title: ''
  type: Login
  url: https://almanac.chat/login
- group: company
  title: ''
  type: Blog
  url: https://almanac.chat/news
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.almanac.chat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://almanac.chat/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://almanac.chat/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/almanachealth
- group: company
  title: ''
  type: Twitter
  url: https://x.com/almanac_health
- group: auth
  href: https://artifacts.apis.io/almanac-health/security/almanac-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/almanac-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://almanac.chat
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/almanac-health
- group: company
  title: ''
  type: Careers
  url: https://almanac.chat/careers
- group: auth
  href: https://artifacts.apis.io/almanac-health/security/almanac-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/almanac-health-domain-security.yml
- group: other
  href: https://artifacts.apis.io/almanac-health/compliance/almanac-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/almanac-health-compliance.yml
created: '2026-07-17'
description: Almanac Health is a clinical AI company building a research-validated clinical decision support platform, delivered as Almanac Chat, that brings specialist-grade, evidence-based answers to clinicians at the point of care. Founded by physician-researcher Cyril Zakka, MD, the platform is designed to work within existing electronic health record (EHR) workflows, is governed by institutional controls, and is grounded in peer-reviewed research rather than pharmaceutical promotion. In April 2026 the company raised a $10 million seed round led by F-Prime with participation from General Catalyst and Lightspeed Venture Partners. This API Evangelist profile currently tracks the company's public web, trust, and security surface; Almanac Health does not publish a public developer API, OpenAPI specification, or SDKs at this time.
image: https://almanac.chat/images/almanac-symbol.svg
layout: provider
modified: '2026-07-18'
name: Almanac Health
nav: Providers
network: true
overview: 'Almanac Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical AI, Artificial Intelligence, and Clinical Decision Support.


  Almanac Health''s developer surface includes signup flow, engineering blog, and 14 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/almanac-health/almanac-health-2026-07-25T195739.png
security:
- kind: domain-security
  name: Almanac Health Domain Security
  slug: almanac-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Almanac Health Trust Center
  slug: almanac-health-trust-center
  summary_line: trust center published
slug: almanac-health
tags:
- Company
- Healthcare
- Clinical AI
- Artificial Intelligence
- Clinical Decision Support
- Medical
- Electronic Health Records
- Health Tech
website: https://almanac.chat/
---
