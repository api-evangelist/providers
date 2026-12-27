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
- description: API information not publicly documented; no developer program or API reference found.
  name: BBN API
  slug: bbn-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/raytheonintelligenceandspace-com/hosts/raytheonintelligenceandspace-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raytheonintelligenceandspace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/raytheonintelligenceandspace-com/vendors/raytheonintelligenceandspace-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raytheonintelligenceandspace-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rtx.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rtx.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.rtx.com/news
- group: auth
  href: https://artifacts.apis.io/raytheonintelligenceandspace-com/security/raytheonintelligenceandspace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raytheonintelligenceandspace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rtx.com/what-we-do/bbn-technologies
- group: commercial
  href: https://artifacts.apis.io/raytheonintelligenceandspace-com/terms/raytheonintelligenceandspace-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raytheonintelligenceandspace-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raytheonintelligenceandspace-com/privacy/raytheonintelligenceandspace-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raytheonintelligenceandspace-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raytheonintelligenceandspace-com/eligibility/raytheonintelligenceandspace-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raytheonintelligenceandspace-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/raytheonintelligenceandspace-com/data-license/raytheonintelligenceandspace-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raytheonintelligenceandspace-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.rtx.com/openapi.json
  - status: 404
    url: https://www.rtx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: BBN, a business unit of Raytheon Intelligence & Space, focuses on advanced communications, cyber, and signal processing technologies for defense and government customers. It develops cutting‑edge networking, AI‑driven analytics, and secure data solutions that support mission‑critical operations worldwide. The unit leverages Raytheon’s extensive aerospace heritage to deliver innovative, resilient systems for modern defense challenges.
image: https://prd-sc102-cdn.rtx.com/-/media/rtx/our-company/who-we-are/bbn/bbn-main/images/bbn_sizzle_2025_frame1_1920x1080.jpg?rev=5204457c4c114826b35945d3a05e5b33&rid=b07712ad28b94b93a524d8bd29ca9d8d
layout: provider
modified: '2026-10-29'
name: BBN
nav: Providers
network: true
overview: BBN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Communications, Cybersecurity, and Signal Processing.
random_paper: 16
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 11.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raytheonintelligenceandspace-com/raytheonintelligenceandspace-com-2026-11-03T141951.png
security:
- kind: domain-security
  name: BBN Domain Security
  slug: raytheonintelligenceandspace-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: raytheonintelligenceandspace-com
tags:
- Company
- Defense
- Communications
- Cybersecurity
- Signal Processing
website: https://www.rtx.com/what-we-do/bbn-technologies
---
