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
- group: auth
  href: https://artifacts.apis.io/securitymetrics/well-known/securitymetrics-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/securitymetrics-blog-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.securitymetrics.com/terms-of-service
- group: agent
  href: https://artifacts.apis.io/securitymetrics/llms/securitymetrics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securitymetrics-llms.txt
- group: auth
  href: https://artifacts.apis.io/securitymetrics/well-known/securitymetrics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/securitymetrics-security.txt
- group: agent
  href: https://artifacts.apis.io/securitymetrics/well-known/securitymetrics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/securitymetrics-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.securitymetrics.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.securitymetrics.com/learn/privacy-vs-security-finding-balance-in-compliance
- group: company
  title: ''
  type: Newsroom
  url: https://www.securitymetrics.com/news
- group: company
  title: ''
  type: Blog
  url: https://blog.securitymetrics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SecurityMetrics
- group: auth
  href: https://artifacts.apis.io/securitymetrics/security/securitymetrics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/securitymetrics-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/securitymetrics/hosts/securitymetrics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/securitymetrics-hosts.yml
- group: other
  href: https://artifacts.apis.io/securitymetrics/vendors/securitymetrics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/securitymetrics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/securitymetrics/security/securitymetrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securitymetrics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.securitymetrics.com
coverage:
  checked: '2026-12-21'
  detail: The website returns a JavaScript shell, preventing machine‑readable documentation.
  evidence:
  - status: 200
    url: https://www.securitymetrics.org
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-21'
description: 'Securitymetrics is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-21'
name: Securitymetrics
nav: Providers
network: true
overview: 'Securitymetrics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Securitymetrics'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Securitymetrics Domain Security
  slug: securitymetrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Securitymetrics Vulnerability Disclosure
  slug: securitymetrics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: securitymetrics
tags:
- Company
website: https://www.securitymetrics.com
---
