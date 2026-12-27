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
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bmi.com/news
- group: agent
  href: https://artifacts.apis.io/bmi/well-known/bmi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bmi-well-known.yml
- group: other
  href: https://artifacts.apis.io/bmi/hosts/bmi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bmi-hosts.yml
- group: other
  href: https://artifacts.apis.io/bmi/vendors/bmi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bmi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bmi/security/bmi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bmi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bmi.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bmi.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bmi.com/legal/terms-and-conditions-of-use
- group: operate
  title: ''
  type: Contact
  url: https://www.bmi.com/contact-us
- group: company
  title: ''
  type: About
  url: https://www.bmi.com/about
- group: commercial
  href: https://artifacts.apis.io/bmi/terms/bmi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bmi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bmi/privacy/bmi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bmi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bmi/eligibility/bmi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bmi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bmi/ai-preferences/bmi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bmi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bmi/data-license/bmi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bmi-data-license.yml
coverage:
  checked: 2026-09-23
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found at the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.bmi.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-23'
description: Broadcast Music, Inc. (BMI) is the largest performing rights organization in the United States, representing songwriters, composers and music publishers. It collects and distributes royalties for public performances of music, offers licensing services to businesses, and provides resources, advocacy, and career development for music creators. BMI also runs programs like Health Connect, Spark, and AI & Copyright initiatives to support its members.
layout: provider
modified: '2026-10-06'
name: BMI
nav: Providers
network: true
overview: 'BMI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Royalties, Licensing, and Advocacy.


  BMI''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/bmi/bmi-2026-10-11T102525.png
security:
- kind: domain-security
  name: BMI Domain Security
  slug: bmi-domain-security
  summary_line: TLSv1.2 · DMARC
slug: bmi
tags:
- Company
- Music
- Royalties
- Licensing
- Advocacy
website: https://bmi.com/
---
