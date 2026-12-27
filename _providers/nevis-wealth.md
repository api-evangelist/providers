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
  type: Blog
  url: https://www.neviswealth.com/news/
- group: company
  title: ''
  type: Website
  url: https://www.neviswealth.com/
- group: operate
  title: ''
  type: Support
  url: mailto:info@neviswealth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neviswealth.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neviswealth.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.neviswealth.com/
- group: design
  href: https://artifacts.apis.io/nevis-wealth/conformance/nevis-wealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nevis-wealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nevis-wealth/security/nevis-wealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevis-wealth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nevis-wealth/terms/nevis-wealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nevis-wealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nevis-wealth/privacy/nevis-wealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nevis-wealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nevis-wealth/compliance/nevis-wealth-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nevis-wealth-compliance.yml
- group: other
  href: https://artifacts.apis.io/nevis-wealth/eligibility/nevis-wealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nevis-wealth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nevis-wealth/data-license/nevis-wealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nevis-wealth-data-license.yml
created: '2026-07-17'
description: Nevis (Nevis Wealth) is an AI platform built for wealth management firms, giving financial advisors an AI assistant that automates administrative work — AI-generated meeting summaries, automatic task capture from client interactions, intelligent meeting-prep briefs, unified AI search across advisory systems, personalized client email drafting, and account-opening automation — so advisors spend more time with clients and less on paperwork. The company is used by advisory firms including United Capital, GC Wealth, Apollon Wealth, and Dodds Wealth, is SOC 2 Type I certified, and has raised $40M in venture funding. Nevis does not currently publish a public API, developer portal, SDKs, or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nevis-wealth.png
layout: provider
modified: '2026-10-06'
name: Nevis Wealth
nav: Providers
network: true
overview: 'Nevis Wealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, WealthTech, and Financial Advisors.


  Nevis Wealth''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 16.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nevis-wealth/nevis-wealth-2026-08-07T185050.png
security:
- kind: domain-security
  name: Nevis Wealth Domain Security
  slug: nevis-wealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nevis-wealth
tags:
- Company
- Fintech
- Wealth Management
- WealthTech
- Financial Advisors
- Artificial Intelligence
website: https://www.neviswealth.com/
---
