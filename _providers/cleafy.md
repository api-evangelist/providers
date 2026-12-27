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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Cleafy fraud detection platform
  name: Cleafy API
  slug: cleafy-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cleafy/well-known/cleafy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleafy-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleafy/hosts/cleafy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleafy-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleafy/vendors/cleafy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleafy-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cleafy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cleafy
- group: auth
  href: https://artifacts.apis.io/cleafy/security/cleafy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleafy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cleafy.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cleafy.com/resources/documents
- group: company
  title: ''
  type: Blog
  url: https://www.cleafy.com/news
- group: operate
  title: ''
  type: Support
  url: https://support.cleafy.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3993512.fs1.hubspotusercontent-na1.net/hubfs/3993512/CLEAFY/Downloadable%20Resources/Legal%20Documentation/Website%20Terms%20of%20Use_2024.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/31282315
- group: commercial
  href: https://artifacts.apis.io/cleafy/terms/cleafy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleafy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleafy/privacy/cleafy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleafy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleafy/compliance/cleafy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cleafy-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/cleafy/data-license/cleafy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleafy-data-license.yml
coverage:
  checked: '2026-10-08'
  detail: Documentation pages are client‑side rendered SPAs, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.cleafy.com/document-category/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-08'
description: Cleafy is a Milan‑based cybersecurity company founded in 2014, providing an AI‑powered fraud detection and prevention platform for banks and financial institutions. Its solution monitors web, mobile and API sessions in real time to detect and stop online banking fraud, account takeover, and other digital threats, serving clients across EMEA, the Americas and Asia.
image: https://cdn.prod.website-files.com/6020129a813fe0c8f1e8053e/6a0efcff2c6691f08cd0b4a4_1bd9910d2177fcb870cb14173c4149f1_Homepage_Nyx_Opengraph.avif
layout: provider
modified: '2026-10-08'
name: Cleafy
nav: Providers
network: true
overview: 'Cleafy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Fraud Prevention, Banking, and Artificial Intelligence.


  Cleafy''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 16.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleafy/cleafy-2026-11-03T124327.png
security:
- kind: domain-security
  name: Cleafy Domain Security
  slug: cleafy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cleafy
tags:
- Company
- Cybersecurity
- Fraud Prevention
- Banking
- Artificial Intelligence
website: https://www.cleafy.com
---
