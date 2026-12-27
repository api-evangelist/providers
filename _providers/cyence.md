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
- description: Partner-gated REST API that exposes Cyence cyber risk analytics — exposure signals, breach-probability and loss estimates, and portfolio accumulation data — for pricing, risk selection, and underwriti
  name: Cyence Cyber Risk API
  slug: cyence-cyber-risk-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.guidewire.com/rss.xml
- group: other
  title: Guidewire
  type: ParentCompany
  url: https://apis.io/providers/guidewire/
- group: auth
  href: https://artifacts.apis.io/cyence/security/cyence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.guidewire.com/products/analytics/cyence
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.guidewire.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.guidewire.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.guidewire.com/developers/apis
- group: company
  title: ''
  type: Blog
  url: https://www.guidewire.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/cyence/security/cyence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cyence-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.guidewire.com/resources/help-and-support/trust-and-security
created: '2026-07-17'
description: Cyence is a cyber risk analytics and modeling solution — originally an independent InsurTech startup (backed by IVP and others) and acquired by Guidewire in 2017 — that helps insurers, reinsurers, brokers, and managing general agents quantify, underwrite, and manage cyber insurance risk in financial terms. It combines internet-scale data collection, data science, and economic loss modeling to produce exposure signals, breach-probability estimates, and portfolio accumulation and catastrophe scenarios. Cyence data and scores are delivered to carriers through Guidewire Cloud and are available via a REST API for pricing, risk selection, and underwriting workflow automation. API access is partner-gated through a Guidewire account rather than a public self-serve developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cyence.png
layout: provider
modified: '2026-10-06'
name: Cyence
nav: Providers
network: true
overview: 'Cyence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Cyber Risk, Insurance, and Insurtech.


  Cyence''s developer surface includes documentation, API reference, engineering blog, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 16.6
      score: 8.2
      weight: 0.15
    base: 11.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 4
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyence/cyence-2026-07-25T211038.png
security:
- kind: domain-security
  name: Cyence Domain Security
  slug: cyence-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Cyence Trust Center
  slug: cyence-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, SOC 3, ISO 27001, ISO 27701, PCI DSS
slug: cyence
tags:
- Company
- Cybersecurity
- Cyber Risk
- Insurance
- Insurtech
- Risk Analytics
- Underwriting
- Guidewire
website: https://www.guidewire.com/products/analytics/cyence
---
