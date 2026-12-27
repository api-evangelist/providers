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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/dux/security/dux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dux-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dux.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drive.google.com/file/d/1qVw8vh_c0Mrk3c4eiqKV_MQoncDv4DQa/view?usp=sharing
- group: other
  href: https://artifacts.apis.io/dux/privacy/dux-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dux-privacy-policy.yml
created: '2026-07-17'
description: Dux is a cybersecurity company building an Agentic Exposure Management platform that uses AI agents to identify which vulnerabilities are truly exploitable, recommend lightweight mitigations, and accelerate patch and remediation work across an organization's attack surface. The company raised a $9M seed round led by Redpoint and TLV Partners in December 2025. It was surfaced as a Redpoint Ventures portfolio company and added to the API Evangelist network; as of this enrichment pass Dux publishes no public API, SDK, developer portal, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dux.png
layout: provider
modified: '2026-07-18'
name: Dux
nav: Providers
network: true
overview: Dux is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Vulnerability Management, and Exposure Management.
random_paper: 17
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dux/dux-2026-07-25T212528.png
security:
- kind: domain-security
  name: Dux Domain Security
  slug: dux-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dux
tags:
- Company
- Security
- Cybersecurity
- Vulnerability Management
- Exposure Management
- Artificial Intelligence
- Agents
website: https://dux.io/
---
