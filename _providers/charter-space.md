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
  href: https://artifacts.apis.io/charter-space/security/charter-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charter-space-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/charter-space/llms/charter-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/charter-space-llms.txt
- group: company
  title: ''
  type: Website
  url: https://charter.space/
- group: company
  title: ''
  type: Blog
  url: https://www.charter.space/news
- group: operate
  title: ''
  type: Support
  url: https://www.charter.space/faq
- group: start
  title: ''
  type: Login
  url: https://ubik.charter.space/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.charter.space/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.charter.space/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/charter-space
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/charter-space
- group: commercial
  href: https://artifacts.apis.io/charter-space/terms/charter-space-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/charter-space-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/charter-space/privacy/charter-space-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charter-space-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/charter-space/eligibility/charter-space-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/charter-space-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/charter-space/ai-preferences/charter-space-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/charter-space-ai-preferences.yml
created: '2026-07-17'
description: Charter Space is a London-based space technology company, founded in 2021, building software and financial infrastructure for the New Space economy. Its flagship product, Ubik, is a browser-native, model-based systems engineering and program management platform that unifies requirements management, project management, block diagrams, test procedures, and scheduling in a single collaborative environment, cutting manual systems-engineering admin for spacecraft programs. Ubik is in beta with organizations including teams at NASA's Jet Propulsion Laboratory and exposes native integrations (OneDrive, Google Drive, Jira, GitHub) plus an API for connecting specialized tooling. Charter has also expanded into space insurance, capturing manufacturing and test data at the source to feed an underwriting interface tied to the largest space-insurance carriers, and operates an insurance brokerage for New Space companies insuring satellites and spacecraft. Backed by Techstars and Capital Factory.
image: https://www.charter.space/images/charter-logotype.svg
layout: provider
modified: '2026-07-18'
name: Charter Space
nav: Providers
network: true
overview: 'Charter Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Space Tech, and Systems Engineering.


  Charter Space''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.61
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/charter-space/charter-space-2026-10-11T183930.png
security:
- kind: domain-security
  name: Charter Space Domain Security
  slug: charter-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: charter-space
tags:
- Company
- Space
- Aerospace
- Space Tech
- Systems Engineering
- Program Management
- Space Insurance
- Satellite
- Mission Management
website: https://charter.space/
---
