---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/trylitos-com/plans/trylitos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trylitos-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trylitos-com/llms/trylitos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trylitos-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trylitos-com/well-known/trylitos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trylitos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trylitos-com/hosts/trylitos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trylitos-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trylitos.com/terms
- group: operate
  title: ''
  type: Support
  url: https://trylitos.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://trylitos.com/status
- group: auth
  title: ''
  type: Security
  url: https://trylitos.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trylitos.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trylitos.com/pricing
- group: start
  title: ''
  type: Login
  url: https://trylitos.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trylitos.com/developers
- group: company
  title: ''
  type: Blog
  url: https://trylitos.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://trylitos.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/trylitos-com/security/trylitos-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trylitos-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trylitos-com/security/trylitos-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trylitos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trylitos-com/security/trylitos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trylitos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trylitos.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.trylitos.com/v1/openapi.json
  - status: 401
    url: https://api.trylitos.com/mcp
  - status: 200
    url: https://trylitos.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Litos provides a platform for resume editing and job application autofill. Users can create, edit, and manage their resumes, automatically fill application forms, track applications, and receive insights to improve their job search. The service offers a dashboard to monitor application status, tools for customizing cover letters, and integrations with major job boards, aiming to streamline the hiring process for job seekers.
image: https://trylitos.com/opengraph-image
layout: provider
modified: '2026-11-27'
name: Litos
nav: Providers
network: true
overview: 'Litos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Resume Editing and Job Application Autofill.


  Litos'' developer surface includes support, pricing, engineering blog, API reference, and 14 more developer resources.'
plans:
- name: Litos Plans Pricing
  plan_count: 3
  slug: trylitos-com-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 26.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 23.8
  previous_composite: 28.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Litos Domain Security
  slug: trylitos-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Litos Vulnerability Disclosure
  slug: trylitos-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Litos Trust Center
  slug: trylitos-com-trust-center
  summary_line: trust center published
slug: trylitos-com
tags:
- Resume Editing
- Job Application Autofill
website: https://trylitos.com/
---
