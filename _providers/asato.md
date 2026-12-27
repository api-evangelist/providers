---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: API documentation not publicly machine‑readable; no OpenAPI/AsyncAPI/GraphQL spec found.
  name: Asato API
  slug: asato-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.asato.ai
- group: commercial
  href: https://artifacts.apis.io/asato/plans/asato-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asato-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.asato.ai/
- group: design
  href: https://artifacts.apis.io/asato/conformance/asato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asato-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asato/llms/asato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asato-llms.txt
- group: agent
  href: https://artifacts.apis.io/asato/well-known/asato-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asato-well-known.yml
- group: other
  href: https://artifacts.apis.io/asato/hosts/asato-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asato-hosts.yml
- group: other
  href: https://artifacts.apis.io/asato/vendors/asato-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asato-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.asato.ai/newsroom
- group: auth
  href: https://artifacts.apis.io/asato/security/asato-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/asato-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/asato/security/asato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asato-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asato.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.asato.ai/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.asato.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.asato.ai/talk-to-sales
- group: operate
  title: ''
  type: StatusPage
  url: https://status.asato.ai/status/url
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asato.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asato.ai/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.asato.ai/security
- group: commercial
  href: https://artifacts.apis.io/asato/terms/asato-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asato-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asato/privacy/asato-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asato-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asato/eligibility/asato-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asato-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/asato/data-license/asato-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asato-data-license.yml
coverage:
  checked: 2026-09-26
  detail: No OpenAPI, AsyncAPI, or GraphQL spec could be retrieved from known API hosts.
  evidence:
  - status: failed
    url: https://api.asato.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Asato is an AI‑powered IT asset optimization platform founded in 2023. It helps enterprises discover, reconcile, and optimize their entire IT asset landscape using autonomous AI agents that continuously aggregate data from SaaS, cloud, hardware, and contracts, turning fragmented records into decision‑grade insights for CIOs. The platform aims to reduce waste, improve spend visibility, and enable strategic resource allocation across software, cloud, and AI services.
image: https://cdn.prod.website-files.com/661f8627cdc522269a1a1906/67fd24f670f933e821190df8_Screenshot%202025-04-14%20at%208.38.32%E2%80%AFPM.avif
layout: provider
modified: '2026-09-26'
name: Asato
nav: Providers
network: true
overview: 'Asato is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, IT Asset Management, Software-as-a-Service, and Cloud.


  Asato''s developer surface includes pricing, documentation, engineering blog, support, and 19 more developer resources.'
plans:
- name: Asato Plans Pricing
  plan_count: 0
  slug: asato-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 25.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 26.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asato/asato-2026-10-11T100456.png
security:
- kind: domain-security
  name: Asato Domain Security
  slug: asato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Asato Trust Center
  slug: asato-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: asato
tags:
- Company
- Artificial Intelligence
- IT Asset Management
- Software-as-a-Service
- Cloud
website: https://www.asato.ai
---
