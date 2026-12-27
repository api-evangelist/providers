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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/trusteed-io/llms/trusteed-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trusteed-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/trusteed-io/well-known/trusteed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trusteed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/trusteed-io/hosts/trusteed-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trusteed-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/trusteed-io/security/trusteed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trusteed-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trusteed.io/
- group: company
  title: ''
  type: Blog
  url: https://trusteed.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trusteed.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trusteed.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://trusteed.io/contact
created: '2026-11-27'
description: Trusteed provides an AI‑powered Red Team and security research workspace that helps security teams cut through alert noise, perform external attack surface management, web application testing, cloud security assessments, and vulnerability scanning. Their platform combines automated scanning with agentic AI to surface real risk, reduce false positives, and accelerate remediation for enterprises and MSSPs.
image: https://trusteed.io/og-default.png
layout: provider
modified: '2026-11-27'
name: Trusteed
nav: Providers
network: true
overview: 'Trusteed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Artificial Intelligence, Red Team, Vulnerability Management, and Enterprise.


  Trusteed''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trusteed Domain Security
  slug: trusteed-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trusteed-io
tags:
- Security
- Artificial Intelligence
- Red Team
- Vulnerability Management
- Enterprise
website: https://trusteed.io/
---
