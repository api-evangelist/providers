---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JobSpidey provides AI‑enhanced job search tools accessible via its developer portal. The docs describe endpoints for resume creation, cover‑letter generation, interview practice and job‑application tr
  name: JobSpidey API
  slug: api
artifact_total: 4
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.jobspidey.com/mcp
- group: commercial
  href: https://artifacts.apis.io/jobspidey-com/plans/jobspidey-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobspidey-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jobspidey-com/conventions/jobspidey-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jobspidey-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/jobspidey-com/conventions/jobspidey-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jobspidey-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jobspidey-com/authentication/jobspidey-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jobspidey-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/jobspidey-com/llms/jobspidey-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobspidey-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jobspidey-com/hosts/jobspidey-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobspidey-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://jobspidey.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.jobspidey.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Jobspidey
- group: auth
  href: https://artifacts.apis.io/jobspidey-com/security/jobspidey-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobspidey-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobspidey.com/
- group: docs
  title: ''
  type: Documentation
  url: https://jobspidey.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://jobspidey.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobspidey.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobspidey.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://jobspidey.com/support
- group: company
  title: ''
  type: Blog
  url: https://jobspidey.com/blog
coverage:
  checked: '2026-11-13'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://dev.jobspidey.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: JobSpidey provides an AI‑enhanced job‑search platform that helps users build ATS‑ready resumes, generate cover letters, practice interviews, and track applications. The service offers a resume builder, AI‑driven content suggestions, and a job‑application tracker, aiming to reduce the time and stress of job hunting while improving candidate outcomes. It targets job seekers of all experience levels, from fresh graduates to senior professionals, and integrates with popular job boards and career resources.
image: https://jobspidey.com/landing/resume-alex-carter.webp
layout: provider
modified: '2026-11-13'
name: JobSpidey
nav: Providers
network: true
overview: 'JobSpidey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Artificial Intelligence, Resume Builder, Career Tools, and Automation.


  JobSpidey''s developer surface includes getting-started guide, authentication, documentation, pricing, support, engineering blog, and 12 more developer resources.'
plans:
- name: JobSpidey Plans Pricing
  plan_count: 3
  slug: jobspidey-com-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 29.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 29.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobspidey-com/jobspidey-com-2026-12-08T221927.png
security:
- kind: authentication
  name: JobSpidey Authentication
  slug: jobspidey-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JobSpidey Domain Security
  slug: jobspidey-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jobspidey-com
tags:
- Job Search
- Artificial Intelligence
- Resume Builder
- Career Tools
- Automation
website: https://jobspidey.com/
---
