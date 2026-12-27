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
  href: https://artifacts.apis.io/arbor/security/arbor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arbor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinarbor.com
- group: start
  title: ''
  type: SignUp
  url: https://my.joinarbor.com/signup
- group: start
  title: ''
  type: Login
  url: https://my.joinarbor.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.joinarbor.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.joinarbor.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinarbor.com/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinarbor.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/arbor/terms/arbor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arbor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arbor/privacy/arbor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arbor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arbor/eligibility/arbor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arbor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arbor/ai-preferences/arbor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arbor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arbor/data-license/arbor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arbor-data-license.yml
created: '2026-07-17'
description: Arbor is a consumer energy savings service operating in deregulated electricity markets across 13 states in the U.S. Northeast, Midwest, and Texas. The Arbor app analyzes a household's current electricity supply rate, matches the customer with vetted alternative suppliers, and automatically switches them to a lower-cost plan when one becomes available, all without changing the utility provider, interrupting service, or charging the customer. Arbor earns revenue through referral fees from energy suppliers rather than from consumers. Founded in 2022 by Andrew Meyer (previously co-founder of Swell Energy), Arbor is backed by First Round Capital, Obvious Ventures, Spring Tide Capital, and Blisce. Arbor is a consumer-facing application and does not currently publish a public API, developer portal, or technical documentation.
image: https://cdn.prod.website-files.com/639048f907672b4a8ce23e82/67d03e2b5b1a3d6fa24a3c06_Arbor-Favicon.png
layout: provider
modified: '2026-07-18'
name: Arbor
nav: Providers
network: true
overview: 'Arbor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity, Utilities, and Sustainability.


  Arbor''s developer surface includes signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arbor/arbor-2026-07-25T201001.png
security:
- kind: domain-security
  name: Arbor Domain Security
  slug: arbor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arbor
tags:
- Company
- Energy
- Electricity
- Utilities
- Sustainability
- Consumer
- Cost Savings
website: https://joinarbor.com
---
