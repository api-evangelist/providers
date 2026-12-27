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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/timesheet-io/plans/timesheet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timesheet-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/timesheet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/timesheet-io/llms/timesheet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timesheet-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/timesheet-io/well-known/timesheet-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/timesheet-io-security.txt
- group: auth
  href: https://artifacts.apis.io/timesheet-io/well-known/timesheet-io-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/timesheet-io-my-security.txt
- group: agent
  href: https://artifacts.apis.io/timesheet-io/well-known/timesheet-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timesheet-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/timesheet-io/hosts/timesheet-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timesheet-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timesheet.io/en/terms
- group: auth
  title: ''
  type: Security
  url: https://timesheet.io/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timesheet.io/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://timesheet.io/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://timesheet.io/en/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/timesheetIO
- group: company
  title: ''
  type: Blog
  url: https://timesheet.io/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.timesheet.io/applications/android-app/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.timesheet.io/
- group: auth
  href: https://artifacts.apis.io/timesheet-io/security/timesheet-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/timesheet-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/timesheet-io/security/timesheet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timesheet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timesheet.io/
created: '2026-11-26'
description: Timesheet.io provides a time‑tracking application for iPhone, Android, and web that records work hours, generates reports, invoices, and handles overtime and absences. It serves freelancers, professionals, and teams who need project‑based time logging, data export, and HR‑related workflows such as contracts, leave requests, and working‑time limits.
image: https://timesheet.io/og/en/home.png
layout: provider
modified: '2026-11-26'
name: Timesheet.io
nav: Providers
network: true
overview: 'Timesheet.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking, Project Management, Human Resources, and Automation.


  Timesheet.io''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Timesheet.io Plans Pricing
  plan_count: 5
  slug: timesheet-io-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 18.8
      score: 28.5
      weight: 0.15
    base: 23.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.32
  coverage:
    artifact_dirs: 13
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Timesheet.io Domain Security
  slug: timesheet-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Timesheet.io Vulnerability Disclosure
  slug: timesheet-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: timesheet-io
tags:
- Time Tracking
- Project Management
- Human Resources
- Automation
website: https://timesheet.io/
---
