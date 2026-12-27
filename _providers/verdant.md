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
  href: https://artifacts.apis.io/verdant/security/verdant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verdant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verdantapp.com/
- group: operate
  title: ''
  type: Support
  url: https://www.verdantapp.com/support
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.verdantapp.com/changelog
- group: operate
  href: https://artifacts.apis.io/verdant/changelog/verdant-changelog.yml
  title: Verdant changelog (structured)
  type: ChangeLog
  url: changelog/verdant-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/UCLf7IUZ6q
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verdantapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verdantapp.com/privacy
- group: commercial
  href: https://artifacts.apis.io/verdant/terms/verdant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/verdant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/verdant/privacy/verdant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verdant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/verdant/eligibility/verdant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/verdant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/verdant/ai-preferences/verdant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/verdant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/verdant/data-license/verdant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/verdant-data-license.yml
created: '2026-07-17'
description: Verdant is an AI-native land-use permitting and planning software platform for local governments, spanning the entire process from a resident's first question through plan review to a commission's final vote. Applicants file complete, compliant applications upfront, and Verdant's AI reads documents, site plans, and diagrams to flag issues and draft staff review reports that municipal staff can approve. The platform is modular, letting jurisdictions buy only the modules they need, configured to their ordinances, workflows, and forms, and includes ordinance-research tooling to benchmark against peer jurisdictions and find gaps in local codes. Verdant is a Y Combinator Summer 2026 company; it currently ships an application product for cities and does not publish a public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verdant.png
layout: provider
modified: '2026-07-21'
name: Verdant
nav: Providers
network: true
overview: 'Verdant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Permitting, Local Government, and Land Use Planning.


  Verdant''s developer surface includes support, changelog, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 16.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.08
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verdant/verdant-2026-09-02T165706.png
security:
- kind: domain-security
  name: Verdant Domain Security
  slug: verdant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verdant
tags:
- Company
- GovTech
- Permitting
- Local Government
- Land Use Planning
- Artificial Intelligence
- Software-as-a-Service
website: https://www.verdantapp.com/
---
