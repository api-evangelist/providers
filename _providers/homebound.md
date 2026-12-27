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
  href: https://artifacts.apis.io/homebound/security/homebound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homebound-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.homebound.com/
- group: company
  title: ''
  type: Blog
  url: https://www.homebound.com/learn
- group: start
  title: ''
  type: Login
  url: https://app.homebound.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homebound.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homebound.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homebound-team
- group: build
  href: https://artifacts.apis.io/homebound/packages/homebound-packages.yml
  title: ''
  type: Packages
  url: packages/homebound-packages.yml
- group: agent
  href: https://artifacts.apis.io/homebound/llms/homebound-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homebound-llms.txt
- group: commercial
  href: https://artifacts.apis.io/homebound/terms/homebound-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/homebound-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/homebound/privacy/homebound-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/homebound-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/homebound/eligibility/homebound-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/homebound-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/homebound/ai-preferences/homebound-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/homebound-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/homebound/data-license/homebound-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/homebound-data-license.yml
created: '2026-07-17'
description: Homebound is a tech-enabled, personalized homebuilder that pairs a proprietary software platform with a managed network of trade partners to build homes on a customer's lot, sell finished and in-progress inventory homes, and run disaster rebuild programs — most notably wildfire recovery in California. Homeowners track budget, schedule, documents, and construction progress through a Homeowner Portal. Backed by Fifth Wall, Forerunner Ventures, and GV, Homebound operates in the construction-tech sector. Homebound does not publish a public developer API or developer portal; its public engineering footprint is the homebound-team GitHub organization and the first-party open-source packages it publishes to the @homebound npm scope (the Beam design system, form-state, and truss). This profile was added to the API Evangelist network as a VC-portfolio lead and enriched from public company surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homebound.png
layout: provider
modified: '2026-07-19'
name: Homebound
nav: Providers
network: true
overview: 'Homebound is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction Technology, Homebuilding, Real Estate, and PropTech.


  Homebound''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.48
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homebound/homebound-2026-07-25T221338.png
security:
- kind: domain-security
  name: Homebound Domain Security
  slug: homebound-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homebound
tags:
- Company
- Construction Technology
- Homebuilding
- Real Estate
- PropTech
- Home Construction
- Disaster Rebuild
website: https://www.homebound.com/
---
