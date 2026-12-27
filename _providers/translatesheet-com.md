---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: TranslateSheet provides AI‑powered translation APIs for Google Workspace and design tools. Documentation is available at the website but no machine‑readable contract was found.
  name: TranslateSheet API
  slug: translatesheet-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/translatesheet-com/plans/translatesheet-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/translatesheet-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.translatesheet.com/security
- group: auth
  href: https://artifacts.apis.io/translatesheet-com/security/translatesheet-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/translatesheet-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/translatesheet-com/llms/translatesheet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/translatesheet-com-llms.txt
- group: other
  href: https://artifacts.apis.io/translatesheet-com/hosts/translatesheet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/translatesheet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/translatesheet-com/vendors/translatesheet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/translatesheet-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/translatesheet-com/security/translatesheet-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/translatesheet-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/translatesheet-com/security/translatesheet-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/translatesheet-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/translatesheet-com/security/translatesheet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/translatesheet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://translatesheet.com/
created: '2026-11-26'
description: TranslateSheet provides AI-powered translation directly within Google Workspace apps and design tools, enabling enterprises to maintain brand‑consistent, human‑level translations across spreadsheets, documents, slides, and design files. Founded in 2025 in Hamburg, Germany, the SaaS platform emphasizes privacy‑by‑design, GDPR compliance, and deep integration with DeepL, offering glossary management, custom terminology, and secure data handling without storing translation content.
image: https://translatesheet.com/api/og/home
layout: provider
modified: '2026-11-26'
name: TranslateSheet
nav: Providers
network: true
overview: TranslateSheet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Translation, Software-as-a-Service, Google Workspace, and GDPR.
plans:
- name: TranslateSheet Plans Pricing
  plan_count: 3
  slug: translatesheet-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 15.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TranslateSheet Domain Security
  slug: translatesheet-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TranslateSheet Vulnerability Disclosure
  slug: translatesheet-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: TranslateSheet Trust Center
  slug: translatesheet-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: translatesheet-com
tags:
- Artificial Intelligence
- Translation
- Software-as-a-Service
- Google Workspace
- GDPR
website: https://translatesheet.com/
---
