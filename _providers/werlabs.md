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
- group: agent
  href: https://artifacts.apis.io/werlabs/llms/werlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/werlabs-llms.txt
- group: other
  href: https://artifacts.apis.io/werlabs/hosts/werlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/werlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/werlabs/vendors/werlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/werlabs-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://werlabs.se/press/
- group: auth
  href: https://artifacts.apis.io/werlabs/security/werlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/werlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.werlabs.se/
- group: docs
  title: ''
  type: Documentation
  url: https://werlabs.se/om-werlabs/
- group: start
  title: ''
  type: GettingStarted
  url: https://werlabs.se/foretagshalsa/
- group: operate
  title: ''
  type: Support
  url: https://werlabs.se/kontakta-oss/
- group: company
  title: ''
  type: Blog
  url: https://werlabs.se/kunskapsbank/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://werlabs.se/om-werlabs/kopvillkor/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://werlabs.se/om-werlabs/integritetspolicy/
- group: commercial
  href: https://artifacts.apis.io/werlabs/terms/werlabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/werlabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/werlabs/privacy/werlabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/werlabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/werlabs/eligibility/werlabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/werlabs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/werlabs/data-license/werlabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/werlabs-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://journal.werlabs.se/mcp
  - status: 200
    url: https://www.werlabs.se/
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Werlabs AB is a Swedish health technology company offering preventive health check‑ups and laboratory testing services. Founded in 2013, Werlabs provides a digital platform where individuals can book comprehensive health examinations, receive personalized results, and access medical advice. The service covers women’s health, men’s health, blood tests, imaging, and chronic‑disease monitoring, partnering with accredited labs such as Synlab, Unilabs, and Karolinska University Laboratory. Werlabs is a registered health care provider with IVO and serves over 445 000 customers across Sweden.
layout: provider
modified: '2026-10-12'
name: Werlabs
nav: Providers
network: true
overview: 'Werlabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Preventive Care, Lab Testing, Sweden, and Digital Health.


  Werlabs'' developer surface includes documentation, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/werlabs/werlabs-2026-11-03T150121.png
security:
- kind: domain-security
  name: Werlabs Domain Security
  slug: werlabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: werlabs
tags:
- Health
- Preventive Care
- Lab Testing
- Sweden
- Digital Health
website: https://www.werlabs.se/
---
