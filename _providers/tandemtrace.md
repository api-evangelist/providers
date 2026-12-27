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
  url: https://tandemtrace.ai/contact
- group: agent
  href: https://artifacts.apis.io/tandemtrace/llms/tandemtrace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tandemtrace-llms.txt
- group: auth
  href: https://artifacts.apis.io/tandemtrace/well-known/tandemtrace-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tandemtrace-www-security.txt
- group: auth
  href: https://artifacts.apis.io/tandemtrace/well-known/tandemtrace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tandemtrace-security.txt
- group: agent
  href: https://artifacts.apis.io/tandemtrace/well-known/tandemtrace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tandemtrace-well-known.yml
- group: other
  href: https://artifacts.apis.io/tandemtrace/hosts/tandemtrace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tandemtrace-hosts.yml
- group: other
  href: https://artifacts.apis.io/tandemtrace/vendors/tandemtrace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tandemtrace-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tandemtrace.ai/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.tandemtrace.ai/blog/
- group: auth
  href: https://artifacts.apis.io/tandemtrace/security/tandemtrace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tandemtrace-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tandemtrace/security/tandemtrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tandemtrace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tandemtrace.ai
- group: other
  href: https://artifacts.apis.io/tandemtrace/privacy/tandemtrace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tandemtrace-privacy-policy.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://signal.tandemtrace.ai/api/mcp
  - status: 200
    url: https://tandemtrace.ai
  reason: partner-login
  state: gated
created: '2026-10-25'
description: TandemTrace provides an autonomous AI-driven security operations layer that reads telemetry from SIEM, EDR, identity and cloud sources via read‑only APIs. It triages alerts at machine speed, enriches them with threat intel, and presents actionable verdicts to SOC analysts. The platform emphasizes human judgment, offering no‑agent, read‑only integration, and aims to reduce noise by up to 99% while maintaining full coverage across major cloud and security tools.
image: https://www.tandemtrace.ai/og-tandemtrace.png
layout: provider
modified: '2026-10-25'
name: TandemTrace
nav: Providers
network: true
overview: 'TandemTrace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Artificial Intelligence, SOC, and Automation.


  TandemTrace''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 10.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TandemTrace Domain Security
  slug: tandemtrace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TandemTrace Vulnerability Disclosure
  slug: tandemtrace-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tandemtrace
tags:
- Company
- Security
- Artificial Intelligence
- SOC
- Automation
website: https://tandemtrace.ai
---
