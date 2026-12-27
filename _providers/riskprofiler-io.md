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
  score: 15.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for RiskProfiler platform providing threat data and management operations.
  name: RiskProfiler API
  slug: riskprofiler-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/riskprofiler-io/vendors/riskprofiler-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riskprofiler-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://riskprofiler.io/terms-conditions
- group: agent
  href: https://artifacts.apis.io/riskprofiler-io/llms/riskprofiler-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riskprofiler-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/riskprofiler-io/well-known/riskprofiler-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riskprofiler-io-security.txt
- group: auth
  href: https://artifacts.apis.io/riskprofiler-io/well-known/riskprofiler-io-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riskprofiler-io-platform-security.txt
- group: auth
  href: https://artifacts.apis.io/riskprofiler-io/well-known/riskprofiler-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riskprofiler-io-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/riskprofiler-io/well-known/riskprofiler-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riskprofiler-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/riskprofiler-io/well-known/riskprofiler-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riskprofiler-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/riskprofiler-io/hosts/riskprofiler-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riskprofiler-io-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://riskprofiler.io/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://riskprofiler.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riskprofiler.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://platform.riskprofiler.io/signin
- group: other
  title: ''
  type: Leadership
  url: https://riskprofiler.io/team
- group: company
  title: ''
  type: Blog
  url: https://riskprofiler.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.riskprofiler.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riskprofiler
- group: auth
  href: https://artifacts.apis.io/riskprofiler-io/security/riskprofiler-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/riskprofiler-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/riskprofiler-io/security/riskprofiler-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riskprofiler-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riskprofiler.io/
coverage:
  checked: '2026-11-23'
  detail: Docs site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.riskprofiler.io/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: RiskProfiler provides AI‑driven external threat management, helping organizations see, prioritize, and eliminate threats across vendors, domains, identities, and digital attack surfaces. Their platform uses autonomous agents to continuously monitor and mitigate risks, delivering actionable insights and automated remediation.
image: https://framerusercontent.com/images/ZAvfMeuPv9Twb0jEgBWxWluTVKA.png
layout: provider
modified: '2026-11-23'
name: RiskProfiler
nav: Providers
network: true
overview: 'RiskProfiler is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, Threat Management, Monitoring, and Automation.


  RiskProfiler''s developer surface includes engineering blog, documentation, and 18 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 18.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RiskProfiler Domain Security
  slug: riskprofiler-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RiskProfiler Vulnerability Disclosure
  slug: riskprofiler-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: riskprofiler-io
tags:
- Security
- Artificial Intelligence
- Threat Management
- Monitoring
- Automation
website: https://riskprofiler.io/
---
