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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/congatec/hosts/congatec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/congatec-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.congatec.com/en/congatec/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.congatec.com/en/congatec/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.congatec.com/en/login/
- group: company
  title: ''
  type: Blog
  url: https://blog.congatec.com/en
- group: auth
  href: https://artifacts.apis.io/congatec/security/congatec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/congatec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.congatec.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.congatec.com/en/technologies/knowledge-base/
- group: operate
  title: ''
  type: Support
  url: https://www.congatec.com/en/congatec-support/
- group: commercial
  href: https://artifacts.apis.io/congatec/terms/congatec-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/congatec-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/congatec/privacy/congatec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/congatec-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/congatec/data-license/congatec-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/congatec-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: The developer documentation is only available as rendered HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.congatec.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-10'
description: Congatec designs and manufactures embedded computer-on-modules (COM) and system-in-package solutions for industrial, automotive, and IoT applications. Their product portfolio includes COM-HPC, COM Express, SMARC, and Qseven modules, along with aReady services, design‑in training, and support resources. Congatec serves sectors such as automation, medical technology, and transportation, offering customizable modules and carrier board designs to meet performance, low‑power, and server‑class requirements.
layout: provider
modified: '2026-10-10'
name: Congatec
nav: Providers
network: true
overview: 'Congatec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Embedded, Hardware, IoT, and Industrial.


  Congatec''s developer surface includes engineering blog, documentation, support, and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 14.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/congatec/congatec-2026-11-03T125058.png
security:
- kind: domain-security
  name: Congatec Domain Security
  slug: congatec-domain-security
  summary_line: TLSv1.3 · DMARC
slug: congatec
tags:
- Company
- Embedded
- Hardware
- IoT
- Industrial
website: https://www.congatec.com
---
