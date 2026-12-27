---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: STRATO HiDrive provides cloud storage and file sharing services. Documentation is available on the STRATO website but no machine‑readable API contract was found.
  name: HiDrive API
  slug: hidrive-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Security
  url: https://www.strato.de/it-security
- group: auth
  href: https://artifacts.apis.io/hidrive/well-known/hidrive-strato-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hidrive-strato-security.txt
- group: auth
  href: https://artifacts.apis.io/hidrive/well-known/hidrive-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hidrive-security.txt
- group: agent
  href: https://artifacts.apis.io/hidrive/well-known/hidrive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hidrive-well-known.yml
- group: other
  href: https://artifacts.apis.io/hidrive/hosts/hidrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hidrive-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.strato.de/server/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strato.de/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.strato.de/faq/help/mail.php?thema=1166
- group: company
  title: ''
  type: Newsroom
  url: https://www.strato.de/press/
- group: auth
  href: https://artifacts.apis.io/hidrive/security/hidrive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hidrive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hidrive/security/hidrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hidrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strato.de/
coverage:
  checked: '2026-10-28'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.strato.de/cloud-speicher/hidrive-business/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: STRATO HiDrive is a German cloud storage service offered by STRATO, providing secure data storage, file sharing, and object storage solutions for businesses and individuals. It emphasizes data protection with AES‑256 encryption, compliance with German regulations, and integration with STRATO’s broader hosting and domain services.
image: https://www.strato.de/_assets/img/_og/de/og_startseite.png
layout: provider
modified: '2026-10-28'
name: STRATO HiDrive
nav: Providers
network: true
overview: 'STRATO HiDrive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Storage, German, Data Protection, AES-256 Encryption, and Business.


  STRATO HiDrive''s developer surface includes support and 11 more developer resources.'
plans:
- name: STRATO HiDrive Plans Pricing
  plan_count: 0
  slug: hidrive-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: STRATO HiDrive Rate Limits
  slug: hidrive-rate-limits
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 11.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 69.6
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.4
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hidrive/hidrive-2026-11-03T133403.png
security:
- kind: authentication
  name: STRATO HiDrive Authentication
  slug: hidrive-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: STRATO HiDrive Domain Security
  slug: hidrive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: STRATO HiDrive Vulnerability Disclosure
  slug: hidrive-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hidrive
tags:
- Cloud Storage
- German
- Data Protection
- AES-256 Encryption
- Business
- Individual
website: https://strato.de/
---
