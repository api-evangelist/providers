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
  url: https://clearcover.com/press/
- group: company
  title: ''
  type: Website
  url: https://clearcover.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.clearcover.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.clearcover.com/docs/category/clearcover-apis
- group: company
  title: ''
  type: Blog
  url: https://blog.clearcover.com/
- group: operate
  title: ''
  type: Support
  url: https://support.clearcover.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Clearcover
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearcover.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearcover.com/privacy/
- group: auth
  href: https://artifacts.apis.io/clearcover/security/clearcover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearcover-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clearcover/llms/clearcover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearcover-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clearcover/terms/clearcover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearcover-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearcover/privacy/clearcover-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearcover-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearcover/eligibility/clearcover-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearcover-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clearcover/ai-preferences/clearcover-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clearcover-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clearcover/data-license/clearcover-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearcover-data-license.yml
created: '2026-07-17'
description: Clearcover is a digital-first auto insurance company that offers customizable, affordable car insurance backed by AI-assisted claims that can resolve eligible claims in minutes rather than days. Customers buy and manage policies through a mobile app, file claims by photographing damage, and track claim status in real time, with coverage spanning liability, comprehensive and collision, medical payments, uninsured/underinsured motorist protection, roadside assistance, and alternate transportation. Clearcover operates across multiple US states through several underwriting entities, distributes through both direct and independent-agent channels, and runs a developer portal for partner and embedded insurance integrations. It was surfaced in the API Evangelist network as a portfolio company of 500 Global and enriched from its public web surface.
image: https://clearcover.com/assets/images/meta-card-clearcover.png
layout: provider
modified: '2026-10-06'
name: Clearcover
nav: Providers
network: true
overview: 'Clearcover is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Auto Insurance, Insurtech, and Financial Services.


  Clearcover''s developer surface includes engineering blog, documentation, support, and 13 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearcover/clearcover-2026-07-25T205539.png
security:
- kind: domain-security
  name: Clearcover Domain Security
  slug: clearcover-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clearcover
tags:
- Company
- Insurance
- Auto Insurance
- Insurtech
- Financial Services
- Claims
- Partner API
website: https://clearcover.com
---
