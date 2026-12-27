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
- group: other
  href: https://artifacts.apis.io/bravely/hosts/bravely-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bravely-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.workbravely.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://api.workbravely.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.workbravely.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://workbravely.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.workbravely.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WorkBravely
- group: auth
  href: https://artifacts.apis.io/bravely/security/bravely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bravely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workbravely.com
- group: commercial
  href: https://artifacts.apis.io/bravely/terms/bravely-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bravely-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bravely/privacy/bravely-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bravely-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bravely/eligibility/bravely-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bravely-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bravely/ai-preferences/bravely-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bravely-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bravely/data-license/bravely-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bravely-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.workbravely.com/openapi.json
  - status: 404
    url: https://api.workbravely.com/openapi.yaml
  - status: 404
    url: https://api.workbravely.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Bravely provides a coaching and training platform for employees, offering products such as Bravely Advance, Boost, Exec, Workshops, and AI-driven Bravely Bea. The platform helps develop critical talent, leadership skills, and on-demand coaching for individuals and executives, with resources like blogs, education, and a demo request. It serves organizations seeking to enhance employee growth and performance through personalized coaching solutions.
layout: provider
modified: '2026-10-03'
name: Bravely
nav: Providers
network: true
overview: 'Bravely is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Coaching, Employee Development, Training Platform, Leadership, and Artificial Intelligence.


  Bravely''s developer surface includes signup flow, engineering blog, documentation, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.16
  coverage:
    artifact_dirs: 14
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
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 11.2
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
screenshot: https://apis.io/screenshots/bravely/bravely-2026-11-03T122516.png
security:
- kind: domain-security
  name: Bravely Domain Security
  slug: bravely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bravely
tags:
- Coaching
- Employee Development
- Training Platform
- Leadership
- Artificial Intelligence
website: https://workbravely.com
---
