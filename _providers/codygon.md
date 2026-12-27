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
- description: Codygon provides AI analytics and data quality platform APIs as described on their documentation site.
  name: Codygon API
  slug: codygon-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/codygon/hosts/codygon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codygon-hosts.yml
- group: other
  href: https://artifacts.apis.io/codygon/vendors/codygon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codygon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codygon.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.codygon.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codygon.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/codygon/security/codygon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codygon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codygon.com/
- group: company
  title: ''
  type: Blog
  url: https://codygon.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://codygon.com/resources
- group: operate
  title: ''
  type: PressReleases
  url: https://codygon.com/press-releases
- group: commercial
  href: https://artifacts.apis.io/codygon/terms/codygon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codygon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codygon/privacy/codygon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codygon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codygon/eligibility/codygon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codygon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codygon/ai-preferences/codygon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codygon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codygon/data-license/codygon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codygon-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: Documentation site renders via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://codygon.com/resources
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-19'
description: Codygon provides an AI analytics and data quality platform for enterprises, offering the Tower dashboard creation tool and the Anode data governance solution. Founded in 2020 in India, it serves customers such as Pfizer, Merck, and Aramco, delivering predictive, prescriptive, and descriptive analytics without requiring SQL or BI teams.
image: https://codygon.com/favicon.svg
layout: provider
modified: '2026-10-19'
name: Codygon
nav: Providers
network: true
overview: 'Codygon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Analytics, Data Quality, and Enterprise.


  Codygon''s developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/codygon/codygon-2026-11-03T124737.png
security:
- kind: domain-security
  name: Codygon Domain Security
  slug: codygon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codygon
tags:
- Company
- Artificial Intelligence
- Analytics
- Data Quality
- Enterprise
website: https://codygon.com/
---
