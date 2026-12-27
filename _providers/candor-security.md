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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Candor insider risk detection and data loss prevention API
  name: Candor API
  slug: candor-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/candor-security/well-known/candor-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/candor-security-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.candor.security/
- group: agent
  href: https://artifacts.apis.io/candor-security/llms/candor-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/candor-security-llms.txt
- group: other
  href: https://artifacts.apis.io/candor-security/hosts/candor-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/candor-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/candor-security/vendors/candor-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/candor-security-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://candor.security/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://candor.security/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.candor.security/
- group: auth
  href: https://artifacts.apis.io/candor-security/security/candor-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/candor-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/candor-security/security/candor-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candor-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://candor.security/
coverage:
  checked: '2026-12-13'
  detail: Documentation is public HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://app.candor.security/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Candor is an AI-powered Data Loss Prevention (DLP) and insider risk platform that helps enterprises detect sensitive data movement, investigate threats, and stop data loss. The solution leverages machine learning to monitor data flows across cloud services, endpoints, and collaboration tools, providing real-time alerts and detailed investigations to protect intellectual property and comply with regulations. Candor aims to reduce insider risk by combining content inspection, user behavior analytics, and automated response capabilities, serving organizations of all sizes seeking robust data security.
image: https://candor.security/logos/candor-mark.svg
layout: provider
modified: '2026-12-13'
name: Candor
nav: Providers
network: true
overview: 'Candor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Data Loss Prevention, Insider Risk, and Artificial Intelligence.


  Candor''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 13.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.49
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Candor Domain Security
  slug: candor-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Candor Trust Center
  slug: candor-security-trust-center
  summary_line: SOC 2
slug: candor-security
tags:
- Company
- Security
- Data Loss Prevention
- Insider Risk
- Artificial Intelligence
website: https://candor.security/
---
