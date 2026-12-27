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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kai-cyber/llms/kai-cyber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kai-cyber-llms.txt
- group: agent
  href: https://artifacts.apis.io/kai-cyber/well-known/kai-cyber-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kai-cyber-well-known.yml
- group: other
  href: https://artifacts.apis.io/kai-cyber/hosts/kai-cyber-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kai-cyber-hosts.yml
- group: other
  href: https://artifacts.apis.io/kai-cyber/vendors/kai-cyber-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kai-cyber-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kai.security/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kai.security/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kai.security/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/kai-cyber/security/kai-cyber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kai-cyber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kai.security/
coverage:
  checked: '2026-12-05'
  detail: No public developer documentation or API specifications are available on the company's website.
  evidence:
  - status: 200
    url: https://www.kai.security/
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Kai provides the Kai Autonomous Defense Platform, an AI‑native solution that automates the full exposure lifecycle for security teams. It aggregates findings from existing security and IT tools, validates exploitability, and performs autonomous remediation or detection deployment across internal and external attack surfaces. The platform is aimed at organizations seeking continuous threat exposure management and machine‑speed risk reduction.
image: https://cdn.prod.website-files.com/697187228e0d4f960b6086d2/6a67637b8ef4f91ddd13b938_Kai%20OpenGraph%20%E2%80%93%20Homepage.png
layout: provider
modified: '2026-12-04'
name: Kai Cyber
nav: Providers
network: true
overview: Kai Cyber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Defense, Continuous Threat Exposure Management, External Attack Surface Management, Cyber Asset Attack Surface Management, and Autonomous Exposure Remediation.
random_paper: 7
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 10.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kai-cyber/kai-cyber-2026-12-08T222322.png
security:
- kind: domain-security
  name: Kai Cyber Domain Security
  slug: kai-cyber-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kai-cyber
tags:
- Autonomous Defense
- Continuous Threat Exposure Management
- External Attack Surface Management
- Cyber Asset Attack Surface Management
- Autonomous Exposure Remediation
- Detection Intelligence
website: https://www.kai.security/
---
