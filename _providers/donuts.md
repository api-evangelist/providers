---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://donuts.domains'', ''status'': 301, ''note'': ''declared website redirects to https://identity.digital/ — a different registrable domain (donuts.domains -> identity.digital), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: 'HTTP Reports API for accredited registrars: retrieves weekly domain and billing report files (CSV, gzip-compressed) from the Identity Digital registry. Authenticated with registrar login credentials o'
  name: Identity Digital Reports API
  slug: identity-digital-reports-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/donuts/security/donuts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donuts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://donuts.domains
- group: docs
  title: ''
  type: Documentation
  url: https://www.identity.digital/help-categories/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.identity.digital/help-articles/reports-api
- group: operate
  title: ''
  type: Support
  url: https://www.identity.digital/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.identity.digital/newsroom
- group: start
  title: ''
  type: Login
  url: https://registrar.identitydigital.services/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.identity.digital/policies/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.identity.digital/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/donuts/terms/donuts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/donuts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/donuts/privacy/donuts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donuts-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/donuts/ai-preferences/donuts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/donuts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/donuts/data-license/donuts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/donuts-data-license.yml
created: '2026-07-17'
description: 'Donuts (now operating as Identity Digital, following the 2022 merger of Donuts Inc. and Afilias) runs the world''s largest portfolio of new generic top-level domains (gTLDs) — more than 280 extensions such as .email, .guru, .social, .live, and .restaurant. As a wholesale domain registry it provides DNS infrastructure, domain-name security, premium-domain services, and rights-protection tooling to the accredited registrars and resellers who sell domains to end customers. Its programmatic surface is registry-oriented and partner-facing: an EPP (Extensible Provisioning Protocol) interface for domain provisioning, a HTTP Reports API that delivers weekly domain and billing report files (CSV.gz over HTTP basic auth), and a Registrar Portal. There is no public REST/OpenAPI developer surface.'
image: https://cdn.prod.website-files.com/643d4b3fc3e02d37e33dd7d5/64931155928ec2e64df108cf_img_opengraph.jpg
layout: provider
modified: '2026-07-18'
name: Donuts
nav: Providers
network: true
overview: 'Donuts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Domains, DNS, and Domain Registry.


  Donuts'' developer surface includes documentation, API reference, support, engineering blog, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 19.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 17.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donuts/donuts-2026-07-25T212257.png
security:
- kind: domain-security
  name: Donuts Domain Security
  slug: donuts-domain-security
  summary_line: TLSv1.3 · DMARC
slug: donuts
tags:
- Company
- Infrastructure
- Domains
- DNS
- Domain Registry
- gTLD
- Registrar
- EPP
website: https://donuts.domains
---
