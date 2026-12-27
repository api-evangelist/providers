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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.air.security/
- group: agent
  href: https://artifacts.apis.io/air/llms/air-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/air-llms.txt
- group: agent
  href: https://artifacts.apis.io/air/well-known/air-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/air-well-known.yml
- group: other
  href: https://artifacts.apis.io/air/hosts/air-hosts.yml
  title: ''
  type: Hosts
  url: hosts/air-hosts.yml
- group: other
  href: https://artifacts.apis.io/air/vendors/air-vendors.yml
  title: ''
  type: Vendors
  url: vendors/air-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.air.security/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.air.security/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.air.security/blog
- group: auth
  href: https://artifacts.apis.io/air/security/air-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/air-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/air/security/air-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.air.security/
- group: commercial
  href: https://artifacts.apis.io/air/terms/air-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/air-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/air/privacy/air-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/air-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/air/compliance/air-compliance.yml
  title: ''
  type: Attestations
  url: compliance/air-compliance.yml
- group: other
  href: https://artifacts.apis.io/air/eligibility/air-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/air-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/air/data-license/air-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/air-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.air.security/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: AIR is a technology company focused on providing secure, scalable, and intelligent cloud-based solutions for enterprise data management and analytics. Backed by Sequoia Capital, AIR leverages cutting‑edge AI and security technologies to help organizations streamline operations, ensure compliance, and unlock insights from their data assets. The company offers a suite of APIs for data ingestion, processing, storage, and visualization, targeting sectors such as finance, healthcare, and logistics. With a commitment to privacy and robust security, AIR aims to be a trusted partner for businesses seeking to modernize their data infrastructure and accelerate digital transformation.
image: https://cdn.prod.website-files.com/6a1557357aace3d4dbe73ca3/6a70a3e27f026e4579411005_a7e3040688d8615fef689d580611dc83_Open%20Graph.jpg
layout: provider
modified: '2026-10-23'
name: AIR
nav: Providers
network: true
overview: 'AIR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Cloud, Artificial Intelligence, and Security.


  AIR''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/air/air-2026-11-03T120551.png
security:
- kind: domain-security
  name: AIR Domain Security
  slug: air-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AIR Trust Center
  slug: air-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: air
tags:
- Company
- Data
- Cloud
- Artificial Intelligence
- Security
website: https://www.air.security/
---
