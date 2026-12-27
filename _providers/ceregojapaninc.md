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
- group: other
  href: https://artifacts.apis.io/ceregojapaninc/vendors/ceregojapaninc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ceregojapaninc-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/automattic
- group: auth
  href: https://artifacts.apis.io/ceregojapaninc/well-known/ceregojapaninc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ceregojapaninc-security.txt
- group: other
  href: https://artifacts.apis.io/ceregojapaninc/hosts/ceregojapaninc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ceregojapaninc-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cerego.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.cerego.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cerego.com/privacy
- group: start
  title: ''
  type: Login
  url: http://cerego.com/signin
- group: auth
  href: https://artifacts.apis.io/ceregojapaninc/security/ceregojapaninc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ceregojapaninc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ceregojapaninc/security/ceregojapaninc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceregojapaninc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jp.cerego.com
- group: commercial
  href: https://artifacts.apis.io/ceregojapaninc/terms/ceregojapaninc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ceregojapaninc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ceregojapaninc/privacy/ceregojapaninc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ceregojapaninc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ceregojapaninc/eligibility/ceregojapaninc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ceregojapaninc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ceregojapaninc/data-license/ceregojapaninc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ceregojapaninc-data-license.yml
coverage:
  checked: '2026-10-08'
  detail: No public developer program or API documentation was found on the company's website.
  evidence:
  - status: 404
    url: https://api.cerego.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Cerego Japan Inc. is an edtech company headquartered in Tokyo, Japan, founded in 2000. It develops AI‑powered adaptive learning platforms that use cognitive science to improve knowledge retention for students, educators, and enterprises. The company offers a suite of products and services for personalized learning, language training, and corporate training, serving clients worldwide.
image: https://64.media.tumblr.com/9b1ccde5aa4ed94f8cc66c7002201cf6/76ebafe147b83a8d-d7/s128x128u_c1/0ec500a787e06b2f9b2e0ba5d5d45a79018f8ad0.pnj
layout: provider
modified: '2026-10-07'
name: Ceregojapaninc
nav: Providers
network: true
overview: 'Ceregojapaninc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EdTech, Adaptive Learning, Artificial Intelligence, Japan, and Education.


  Ceregojapaninc''s developer surface includes support and 14 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 18.4
      score: 21.4
      weight: 0.15
    base: 15.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ceregojapaninc/ceregojapaninc-2026-11-03T123720.png
security:
- kind: domain-security
  name: Ceregojapaninc Domain Security
  slug: ceregojapaninc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ceregojapaninc Vulnerability Disclosure
  slug: ceregojapaninc-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: ceregojapaninc
tags:
- EdTech
- Adaptive Learning
- Artificial Intelligence
- Japan
- Education
website: https://jp.cerego.com
---
