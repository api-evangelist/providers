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
- group: auth
  href: https://artifacts.apis.io/studentfinance/security/studentfinance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studentfinance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.studentfinance.com
created: '2026-07-17'
description: StudentFinance is a European fintech company, backed by Seedcamp, focused on financing access to education and career development (income-share and deferred-payment models for students and upskilling programs). Surfaced as a Seedcamp portfolio company and added to the API Evangelist network, its public presence is currently a minimal Webflow marketing site; an enrichment pass found no public API, developer portal, documentation, SDKs, or /.well-known discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/studentfinance.png
layout: provider
modified: '2026-07-21'
name: StudentFinance
nav: Providers
network: true
overview: StudentFinance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Education, Financing, and Students.
random_paper: 19
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.39
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/studentfinance/studentfinance-2026-09-02T161030.png
security:
- kind: domain-security
  name: StudentFinance Domain Security
  slug: studentfinance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: studentfinance
tags:
- Company
- Fintech
- Education
- Financing
- Students
- Startups
website: https://www.studentfinance.com
---
