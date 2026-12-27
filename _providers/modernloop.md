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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://modernloop.com
- group: company
  title: ''
  type: Blog
  url: https://modernloop.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://modernloop.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app.modernloop.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modernloop.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modernloop.com/privacy/
- group: build
  title: ''
  type: Integrations
  url: https://modernloop.com/integrations/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modernloop.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.modernloop.io/
- group: auth
  title: ''
  type: Compliance
  url: https://modernloop.com/security/
- group: operate
  title: ''
  type: SLA
  url: https://modernloop.com/sla/
- group: design
  href: https://artifacts.apis.io/modernloop/lifecycle/modernloop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modernloop-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/modernloop/security/modernloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modernloop-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/modernloop/well-known/modernloop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modernloop-well-known.yml
- group: agent
  href: https://artifacts.apis.io/modernloop/llms/modernloop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modernloop-llms.txt
- group: commercial
  href: https://artifacts.apis.io/modernloop/terms/modernloop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modernloop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modernloop/privacy/modernloop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modernloop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modernloop/compliance/modernloop-compliance.yml
  title: ''
  type: Attestations
  url: compliance/modernloop-compliance.yml
- group: other
  href: https://artifacts.apis.io/modernloop/eligibility/modernloop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modernloop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modernloop/ai-preferences/modernloop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modernloop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/modernloop/data-license/modernloop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modernloop-data-license.yml
created: '2026-07-17'
description: 'ModernLoop is an automated interview scheduling and recruiting-operations platform for talent-acquisition teams, now paired with "Taylor AI," a configurable AI recruiting agent. It coordinates interviewer calendars, balances load, and schedules complex interview loops across time zones to cut time-to-hire and improve candidate experience. ModernLoop integrates deeply with applicant tracking systems (Greenhouse, Lever, Ashby, Workday, SmartRecruiters, Avature), calendar and video tools (Google, Microsoft Outlook/Teams, Zoom, Google Meet), communication (Slack, Gmail), coding assessment (CoderPad, CodeSignal, Codility, HackerRank), and SSO providers (Okta, Microsoft Entra ID). The platform is delivered as SaaS: it consumes partner APIs but does not publish a public developer API, SDK, or MCP server. Backed by Accel. This profile was enriched from ModernLoop''s public site, trust center, and status page.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/modernloop.png
layout: provider
modified: '2026-07-20'
name: ModernLoop
nav: Providers
network: true
overview: 'ModernLoop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Recruiting, Interview Scheduling, and Talent Acquisition.


  ModernLoop''s developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 21.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.82
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 20.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modernloop/modernloop-2026-08-07T184020.png
security:
- kind: domain-security
  name: ModernLoop Domain Security
  slug: modernloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ModernLoop Trust Center
  slug: modernloop-trust-center
  summary_line: SOC 2 Type 2, ISO 27001:2022, ISO 27701:2019
slug: modernloop
tags:
- Company
- Human Resources
- Recruiting
- Interview Scheduling
- Talent Acquisition
- Hiring
- AI Agents
- Software-as-a-Service
website: https://modernloop.com
---
