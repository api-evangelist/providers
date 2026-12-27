---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 6.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Vertical Weather Agentic Access
  operation_count: 2
  slug: verticalweather-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Public Vertical Weather API providing atmospheric data for aerospace applications.
  name: Vertical Weather API
  slug: vertical-weather-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/verticalweather-com/agentic-access/verticalweather-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verticalweather-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/verticalweather-com/rules/verticalweather-com-rules.yml
  title: ''
  type: Spectral
  url: rules/verticalweather-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/verticalweather-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/verticalweather-com/changelog/verticalweather-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/verticalweather-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/verticalweather-com/authentication/verticalweather-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verticalweather-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/verticalweather-com/errors/verticalweather-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verticalweather-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verticalweather-com/conformance/verticalweather-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verticalweather-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verticalweather-com/llms/verticalweather-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verticalweather-com-llms.txt
- group: other
  href: https://artifacts.apis.io/verticalweather-com/hosts/verticalweather-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verticalweather-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/verticalweather-com/vendors/verticalweather-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verticalweather-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/verticalweather-com/packages/verticalweather-com-packages.yml
  title: ''
  type: SDKs
  url: packages/verticalweather-com-packages.yml
- group: build
  href: https://artifacts.apis.io/verticalweather-com/packages/verticalweather-com-packages.yml
  title: ''
  type: Packages
  url: packages/verticalweather-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verticalweather.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verticalweather.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://verticalweather.com/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://verticalweather.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/verticalweather-com/security/verticalweather-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verticalweather-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verticalweather.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://verticalweather.com/guide/requests/
created: '2026-11-27'
description: Public access to the Vertical Weather API has ended. Its weather technology now serves Fly it and log it (Fili Rocketry). The service provides atmospheric data for aerospace applications, offering endpoints for current conditions, forecasts, and historical observations. It is hosted on verticalweather.com and includes documentation, changelog, and legal pages.
layout: provider
modified: '2026-11-27'
name: Vertical Weather
nav: Providers
network: true
overview: 'Vertical Weather is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Data, and Aerospace.


  The Vertical Weather catalog on APIs.io includes 1 Spectral governance ruleset.


  Vertical Weather''s developer surface includes changelog, authentication, API reference, getting-started guide, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Vertical Weather API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: verticalweather-com-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 23.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vertical Weather Authentication
  slug: verticalweather-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vertical Weather Domain Security
  slug: verticalweather-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: verticalweather-com-atmosphere
  slug: verticalweather-com-atmosphere
  url: https://artifacts.apis.io/verticalweather-com/skills/verticalweather-com-atmosphere.md
slug: verticalweather-com
tags:
- Company
- Weather
- Data
- Aerospace
website: https://verticalweather.com/
---
