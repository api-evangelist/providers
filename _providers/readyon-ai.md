---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: ReadyOn Agentic Access
  operation_count: 50
  slug: readyon-ai-agentic-access
  summary_line: 50 operations · 36 acting
api_count: 2
apis:
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Attributes API from ReadyOn, for attributes.
  name: ReadyOn Attributes API
  slug: readyon-ai-attributes-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Authentication API from ReadyOn, for authentication.
  name: ReadyOn Authentication API
  slug: readyon-ai-authentication-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Automated Scheduling API from ReadyOn, for automated scheduling.
  name: ReadyOn Automated Scheduling API
  slug: readyon-ai-automated-scheduling-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Hierarchies API from ReadyOn, for hierarchies.
  name: ReadyOn Hierarchies API
  slug: readyon-ai-hierarchies-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Hierarchy Management API from ReadyOn, for hierarchy management.
  name: ReadyOn Hierarchy Management API
  slug: readyon-ai-hierarchy-management-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Notifications API from ReadyOn, for notifications.
  name: ReadyOn Notifications API
  slug: readyon-ai-notifications-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Reporting API from ReadyOn, for reporting.
  name: ReadyOn Reporting API
  slug: readyon-ai-reporting-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Robo-Fill Scheduling API from ReadyOn, for robo-fill scheduling.
  name: ReadyOn Robo-Fill Scheduling API
  slug: readyon-ai-robo-fill-scheduling-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Schedules API from ReadyOn, for schedules.
  name: ReadyOn Schedules API
  slug: readyon-ai-schedules-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Shift Management API from ReadyOn, for shift management.
  name: ReadyOn Shift Management API
  slug: readyon-ai-shift-management-api
- baseURL: https://api.readyon.com
  baseurl_source: declared
  description: The Workers API from ReadyOn, for workers.
  name: ReadyOn Workers API
  slug: readyon-ai-workers-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/readyon-ai/agentic-access/readyon-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/readyon-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/readyon-ai/rules/readyon-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/readyon-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/readyon-ai/vocabulary/readyon-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/readyon-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/readyon-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/readyon-ai/conventions/readyon-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/readyon-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.readyon.ai/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.readyon.ai/
- group: design
  href: https://artifacts.apis.io/readyon-ai/lifecycle/readyon-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/readyon-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/readyon-ai/errors/readyon-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/readyon-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/readyon-ai/conformance/readyon-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/readyon-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/readyon-ai/hosts/readyon-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/readyon-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/readyon-ai/vendors/readyon-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/readyon-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/readyon-ai/authentication/readyon-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/readyon-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/readyon-ai/security/readyon-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/readyon-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/readyon-ai/security/readyon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readyon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.readyon.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.readyon.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.readyon.ai/docs/readyon-apis/31c457nbb94eb-ready-on-api-suite
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.readyon.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.readyon.ai/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/readyon-ai/
- group: company
  title: ''
  type: About
  url: https://www.readyon.ai/about
- group: company
  title: ''
  type: Careers
  url: https://www.readyon.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.readyon.ai/contact
- group: other
  title: ''
  type: AITransparency
  url: https://cdn.prod.website-files.com/69c2548175602c93430de36d/6aff3aefd1b0fb53ade506ae_ReadyOn-Responsible-AI-Statement.pdf
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.readyon.ai/privacy-policy
created: '2026-12-23'
description: ReadyOn (ReadyOn, Inc.) builds an AI system of action for frontline labor operations at enterprise scale, used by event venues, hotels and resorts, food services, retail, distribution and facility operators. It forecasts labor demand by hour, role and location, matches full-time, part-time and contingent workers to open shifts, handles call-outs and backfill by seniority, and surfaces labor cost and coverage drift to managers. The ReadyOn API Suite, documented on a Stoplight portal at docs.readyon.ai, exposes workers, schedules and shifts, attributes, organizational hierarchies, reporting, notifications, automated and robo-fill scheduling over REST with bearer JWT and OAuth 2.0 client-credentials authentication.
image: https://cdn.prod.website-files.com/69c2548175602c93430de36d/69ef2079ccd2e953c1dd19c1_open%20graph%202.webp
layout: provider
modified: '2026-12-23'
name: ReadyOn
nav: Providers
network: true
overview: 'ReadyOn publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Attributes API, Authentication API, Automated Scheduling API, and 8 more. Tagged areas include Company, Workforce Management, Scheduling, Frontline Workforce, and Human Resources.


  The ReadyOn catalog on APIs.io includes 1 Spectral governance ruleset.


  ReadyOn''s developer surface includes authentication, documentation, API reference, and 23 more developer resources.'
plans:
- name: ReadyOn Plans Pricing
  plan_count: 0
  slug: readyon-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: ReadyOn Rate Limits
  slug: readyon-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: ReadyOn API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 6
  slug: readyon-ai-rules
scopes:
- name: ReadyOn Scopes
  scope_count: 0
  slug: readyon-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.07
      facet: regulatory
      mean: 18.8
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.8
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 13.7
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ReadyOn Authentication
  slug: readyon-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ReadyOn Domain Security
  slug: readyon-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ReadyOn Trust Center
  slug: readyon-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: build-schedule
  slug: readyon-ai-build-schedule
  url: https://artifacts.apis.io/readyon-ai/skills/readyon-ai-build-schedule.md
- name: readyon-ai-create-and-auto-schedule
  slug: readyon-ai-create-and-auto-schedule
  url: https://artifacts.apis.io/readyon-ai/skills/readyon-ai-create-and-auto-schedule.md
- name: readyon-ai-create-and-get-worker
  slug: readyon-ai-create-and-get-worker
  url: https://artifacts.apis.io/readyon-ai/skills/readyon-ai-create-and-get-worker.md
- name: fill-open-shifts
  slug: readyon-ai-fill-open-shifts
  url: https://artifacts.apis.io/readyon-ai/skills/readyon-ai-fill-open-shifts.md
- name: onboard-workers
  slug: readyon-ai-onboard-workers
  url: https://artifacts.apis.io/readyon-ai/skills/readyon-ai-onboard-workers.md
slug: readyon-ai
tags:
- Company
- Workforce Management
- Scheduling
- Frontline Workforce
- Human Resources
- Labor Optimization
- Artificial Intelligence
- Shift Management
website: https://www.readyon.ai/
---
