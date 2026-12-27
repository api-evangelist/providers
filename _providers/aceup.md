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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://trust.aceup.com
- group: auth
  href: https://artifacts.apis.io/aceup/well-known/aceup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aceup-security.txt
- group: agent
  href: https://artifacts.apis.io/aceup/well-known/aceup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aceup-well-known.yml
- group: other
  href: https://artifacts.apis.io/aceup/hosts/aceup-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aceup-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.aceup.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aceup
- group: auth
  href: https://artifacts.apis.io/aceup/security/aceup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aceup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aceup/security/aceup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aceup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aceup.com/
coverage:
  checked: '2026-12-22'
  detail: No public developer documentation or API specification was found for AceUp.
  evidence:
  - status: 0
    url: https://api.aceup.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: AceUp provides AI‑enhanced human leadership coaching solutions for enterprises, combining artificial intelligence insights with experienced coaches to improve team performance, decision‑making and organizational culture. Their platform offers personalized coaching plans, analytics dashboards, and integration capabilities for HR and learning systems, aiming to help companies develop resilient, high‑performing leaders in a data‑driven way. The service targets large organizations seeking scalable leadership development and measurable impact on employee engagement and business outcomes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aceup.png
layout: provider
modified: '2026-07-17'
name: AceUp
nav: Providers
network: true
overview: AceUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Coaching, Leadership, Enterprise, and Human Resources.
random_paper: 6
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 18.8
      score: 18.8
      weight: 0.15
    base: 9.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.6
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 1.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aceup/aceup-2026-07-25T181454.png
security:
- kind: domain-security
  name: AceUp Domain Security
  slug: aceup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AceUp Vulnerability Disclosure
  slug: aceup-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aceup
tags:
- Artificial Intelligence
- Coaching
- Leadership
- Enterprise
- Human Resources
website: https://aceup.com/
---
