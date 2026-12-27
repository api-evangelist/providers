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
- group: company
  title: ''
  type: Website
  url: https://umony.com
- group: operate
  title: ''
  type: Support
  url: https://umony.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://umony.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/umony
- group: design
  href: https://artifacts.apis.io/umony/conformance/umony-conformance.yml
  title: ''
  type: Conformance
  url: conformance/umony-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://umony.com/about
- group: agent
  href: https://artifacts.apis.io/umony/llms/umony-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/umony-llms.txt
- group: auth
  href: https://artifacts.apis.io/umony/security/umony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/umony-domain-security.yml
- group: other
  href: https://artifacts.apis.io/umony/privacy/umony-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/umony-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/umony/compliance/umony-compliance.yml
  title: ''
  type: Attestations
  url: compliance/umony-compliance.yml
created: '2026-07-17'
description: Umony is a London-based communications compliance platform, founded in 2017 and backed by Seedcamp, that captures, records, and archives employee voice calls, SMS, WhatsApp, and Microsoft Teams conversations at the telecom-network level for banks and other regulated financial institutions. Its platform spans the Umony App (BYOD softphone), Umony Mobile (eSIM carrier-level capture), and Umony Archive with AI risk scoring, and the company holds BSI-certified ISO 27001:2022, ISO 42001:2023, and ISO 22301:2019 certifications. Umony publishes no public developer API surface today.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/umony.png
layout: provider
modified: '2026-07-21'
name: Umony
nav: Providers
network: true
overview: 'Umony is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Communications, Call Recording, and Archiving.


  Umony''s developer surface includes support and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/umony/umony-2026-09-02T164821.png
security:
- kind: domain-security
  name: Umony Domain Security
  slug: umony-domain-security
  summary_line: TLSv1.3 · HSTS
slug: umony
tags:
- Company
- Compliance
- Communications
- Call Recording
- Archiving
- RegTech
- Financial Services
website: https://umony.com
---
