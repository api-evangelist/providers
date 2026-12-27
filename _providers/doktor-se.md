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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/doktor-se/llms/doktor-se-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doktor-se-llms.txt
- group: agent
  href: https://artifacts.apis.io/doktor-se/well-known/doktor-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doktor-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/doktor-se/hosts/doktor-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doktor-se-hosts.yml
- group: other
  href: https://artifacts.apis.io/doktor-se/vendors/doktor-se-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doktor-se-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://doktor.se/press/
- group: auth
  href: https://artifacts.apis.io/doktor-se/security/doktor-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doktor-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doktor.se/
- group: docs
  title: ''
  type: Documentation
  url: https://doktor.se/om-oss
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doktor.se/allmanna-villkor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doktor.se/integritetspolicy
- group: company
  title: ''
  type: Blog
  url: https://doktor.se/artiklar
- group: commercial
  href: https://artifacts.apis.io/doktor-se/terms/doktor-se-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doktor-se-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doktor-se/privacy/doktor-se-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doktor-se-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doktor-se/eligibility/doktor-se-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doktor-se-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/doktor-se/data-license/doktor-se-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doktor-se-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: The site provides no machine‑readable API specification and no documentation host was discovered.
  evidence:
  - status: 200
    url: https://doktor.se/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Doktor.se is a Swedish digital healthcare platform offering online medical consultations, prescription services, and access to a network of primary care clinics. Users can book appointments, receive medical advice via chat or video within minutes, and manage prescriptions through the app. The service emphasizes rapid access to licensed healthcare professionals and integrates vaccination and testing services across Sweden.
image: https://a.storyblok.com/f/205847/1600x900/c831f343b0/doktorse-og-image.png
layout: provider
modified: '2026-10-12'
name: Doktor.se
nav: Providers
network: true
overview: 'Doktor.se is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Telehealth, Sweden, and Digital Health.


  Doktor.se''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 13.5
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
screenshot: https://apis.io/screenshots/doktor-se/doktor-se-2026-11-03T130914.png
security:
- kind: domain-security
  name: Doktor.se Domain Security
  slug: doktor-se-domain-security
  summary_line: TLSv1.3 · DMARC
slug: doktor-se
tags:
- Healthcare
- Telehealth
- Sweden
- Digital Health
website: https://doktor.se/
---
