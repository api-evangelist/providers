---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thedeskmonitor.com/legal/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/thedeskmonitor-com/plans/thedeskmonitor-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thedeskmonitor-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thedeskmonitor-com/changelog/thedeskmonitor-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thedeskmonitor-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://thedeskmonitor.com/security
- group: auth
  href: https://artifacts.apis.io/thedeskmonitor-com/authentication/thedeskmonitor-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thedeskmonitor-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/thedeskmonitor-com/conformance/thedeskmonitor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thedeskmonitor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thedeskmonitor-com/llms/thedeskmonitor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thedeskmonitor-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thedeskmonitor-com/well-known/thedeskmonitor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thedeskmonitor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thedeskmonitor-com/hosts/thedeskmonitor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thedeskmonitor-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thedeskmonitor-com/vendors/thedeskmonitor-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thedeskmonitor-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://thedeskmonitor.com/company/security
- group: company
  title: ''
  type: Newsroom
  url: https://thedeskmonitor.com/press
- group: start
  title: ''
  type: Login
  url: https://thedeskmonitor.com/account/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://thedeskmonitor.com/resources/changelog
- group: auth
  href: https://artifacts.apis.io/thedeskmonitor-com/security/thedeskmonitor-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thedeskmonitor-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/thedeskmonitor-com/security/thedeskmonitor-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thedeskmonitor-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thedeskmonitor-com/security/thedeskmonitor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thedeskmonitor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thedeskmonitor.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://thedeskmonitor.com/help
- group: operate
  title: ''
  type: Support
  url: https://thedeskmonitor.com/help
- group: company
  title: ''
  type: Blog
  url: https://thedeskmonitor.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://thedeskmonitor.com/pricing
coverage:
  checked: '2026-11-26'
  detail: API documentation requires contacting sales and provides no public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://thedeskmonitor.com/resources/api-docs
  reason: sales-gate
  state: gated
created: '2026-11-25'
description: TheDeskMonitor provides AI‑powered workforce productivity and cost intelligence, offering real‑time dashboards, time tracking, screenshots, payroll calculator, and AI assistant features. It serves remote teams, agencies, enterprises, and startups with free community plans and paid tiers, emphasizing privacy mode, GDPR compliance, and integrations with AI tools like Claude, Copilot, and Gemini. The platform aims to improve employee transparency, productivity scoring, and cost management while allowing employees to view their own dashboards and control privacy settings.
image: https://thedeskmonitor.com/img/og-default.png
layout: provider
modified: '2026-11-25'
name: TheDeskMonitor
nav: Providers
network: true
overview: 'TheDeskMonitor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workforce, Productivity, Cost Intelligence, and Remote Teams.


  TheDeskMonitor''s developer surface includes changelog, authentication, getting-started guide, support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: TheDeskMonitor Plans Pricing
  plan_count: 5
  slug: thedeskmonitor-com-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 28.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.95
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.1
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TheDeskMonitor Authentication
  slug: thedeskmonitor-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TheDeskMonitor Domain Security
  slug: thedeskmonitor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TheDeskMonitor Vulnerability Disclosure
  slug: thedeskmonitor-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: TheDeskMonitor Trust Center
  slug: thedeskmonitor-com-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: thedeskmonitor-com
tags:
- Artificial Intelligence
- Workforce
- Productivity
- Cost Intelligence
- Remote Teams
website: https://thedeskmonitor.com/
---
