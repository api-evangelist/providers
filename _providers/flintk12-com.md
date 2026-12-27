---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flint provides educational platform APIs; documentation is not publicly machine‑readable.
  name: Flint API
  slug: flint-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flintk12-com/plans/flintk12-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flintk12-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flintk12-com/changelog/flintk12-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flintk12-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/flintk12-com/conformance/flintk12-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flintk12-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flintk12-com/llms/flintk12-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flintk12-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/flintk12-com/well-known/flintk12-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flintk12-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flintk12-com/hosts/flintk12-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flintk12-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flintk12-com/vendors/flintk12-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flintk12-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flintk12.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.flintk12.com
- group: auth
  title: ''
  type: Security
  url: https://flintk12.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flintk12.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://flintk12.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://flintk12.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://flintk12.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://flintk12.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.flintk12.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlintK12
- group: auth
  href: https://artifacts.apis.io/flintk12-com/security/flintk12-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flintk12-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://flintk12.com/
coverage:
  checked: '2026-12-16'
  detail: Documentation pages return HTML shells and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://api.flintk12.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Flint provides an AI‑driven learning management system for schools and districts. It offers tools for teachers to build, assign, and monitor activities, and for students to receive personalized tutoring and feedback. The platform integrates with existing school systems for rostering, sign‑in, and privacy management.
image: https://flintk12.com/images/og-agentic-lms.png
layout: provider
modified: '2026-12-16'
name: Flint
nav: Providers
network: true
overview: 'Flint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Tutoring, Education Technology, Schools, Teachers, and Students.


  Flint''s developer surface includes changelog, support, pricing, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Flint Plans Pricing
  plan_count: 2
  slug: flintk12-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 18.4
      score: 23.1
      weight: 0.15
    base: 24.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.0
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flint Domain Security
  slug: flintk12-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flintk12-com
tags:
- AI Tutoring
- Education Technology
- Schools
- Teachers
- Students
- Curriculum
website: http://flintk12.com/
---
