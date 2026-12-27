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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://scytale.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://scytale.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://scytale.ai/resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scytale.ai/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://scytale.ai/security/
- group: auth
  title: ''
  type: Compliance
  url: https://scytale.ai/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.scytale.ai/
- group: start
  title: ''
  type: Login
  url: https://app.scytale.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scytale-ai
- group: auth
  href: https://artifacts.apis.io/scytale/security/scytale-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scytale-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scytale/security/scytale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scytale-domain-security.yml
- group: other
  href: https://artifacts.apis.io/scytale/privacy/scytale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scytale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scytale/compliance/scytale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scytale-compliance.yml
created: '2026-07-17'
description: Scytale is an AI-powered Governance, Risk, and Compliance (GRC) platform that automates security compliance for cloud and SaaS companies. It combines AI agents with in-house compliance experts to automate evidence collection, continuous control monitoring, cross-framework control mapping, and audit-readiness across 80+ frameworks including SOC 2, ISO 27001, ISO 42001, HIPAA, PCI DSS, GDPR, SOX ITGC, C5, and CMMC. The platform connects to cloud providers, LLMs, HRIS, and security tooling, and offers a customizable customer-facing Trust Center plus integrated penetration testing. Scytale is backed by Bessemer Venture Partners.
image: https://scytale.ai/wp-content/uploads/2026/04/Scytale-white-logo.svg
layout: provider
modified: '2026-07-21'
name: Scytale
nav: Providers
network: true
overview: 'Scytale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Compliance, Governance, and Risk Management.


  Scytale''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/scytale/scytale-2026-09-02T154625.png
security:
- kind: domain-security
  name: Scytale Domain Security
  slug: scytale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Scytale Trust Center
  slug: scytale-trust-center
  summary_line: SOC 2, ISO 27001, ISO 42001, CSA STAR Level 1, GDPR
slug: scytale
tags:
- Company
- Cloud
- Compliance
- Governance
- Risk Management
- Security
- GRC
- SOC 2
- ISO 27001
- Audit
- Trust Center
website: https://scytale.ai/
---
