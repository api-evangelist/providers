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
api_count: 1
apis:
- description: Help library for Ab Initio platform
  name: Ab Initio Help Library
  slug: ab-initio-help-library
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/abinitio/hosts/abinitio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abinitio-hosts.yml
- group: other
  href: https://artifacts.apis.io/abinitio/vendors/abinitio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abinitio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abinitio.com/de/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abinitio.com/de/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/abinitio/security/abinitio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abinitio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.abinitio.com
- group: commercial
  href: https://artifacts.apis.io/abinitio/terms/abinitio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abinitio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abinitio/eligibility/abinitio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abinitio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abinitio/ai-preferences/abinitio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abinitio-ai-preferences.yml
coverage:
  checked: '2026-10-03'
  detail: Docs site returns only a JavaScript shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.abinitio.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: Ab Initio provides an enterprise data platform that enables large-scale data processing, integration, and analytics across diverse industries. Its software automates data ingestion, transformation, and delivery, supporting batch and real‑time workloads on cloud and on‑premises environments. The platform emphasizes scalability, self‑service, and governance, helping organizations turn massive data streams into actionable insights.
image: https://www.abinitio.com/pub/abinitio-og.jpg
layout: provider
modified: '2026-10-03'
name: Ab Initio
nav: Providers
network: true
overview: Ab Initio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Platform, Enterprise Software, Integration, and Analytics.
random_paper: 7
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abinitio/abinitio-2026-10-11T092418.png
security:
- kind: domain-security
  name: Ab Initio Domain Security
  slug: abinitio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abinitio
tags:
- Company
- Data Platform
- Enterprise Software
- Integration
- Analytics
website: https://www.abinitio.com
---
