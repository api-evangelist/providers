---
access_model:
  confidence: medium
  label: Enterprise contact-sales only; no published pricing and no self-service signup
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.fisglobal.com/products/fis-data-integrity-manager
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.fisglobal.com/insights
- group: company
  title: ''
  type: Website
  url: https://www.fisglobal.com/products/fis-data-integrity-manager
- group: auth
  href: https://artifacts.apis.io/intellimatch/security/intellimatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intellimatch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/intellimatch/well-known/intellimatch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intellimatch-well-known.yml
- group: auth
  href: https://artifacts.apis.io/intellimatch/well-known/intellimatch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/intellimatch-security.txt
- group: auth
  href: https://artifacts.apis.io/intellimatch/security/intellimatch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/intellimatch-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fisglobal.com/en/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/intellimatch/conformance/intellimatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intellimatch-conformance.yml
- group: design
  href: https://artifacts.apis.io/intellimatch/lifecycle/intellimatch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/intellimatch-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/intellimatch/plans/intellimatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intellimatch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intellimatch/rate-limits/intellimatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intellimatch-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/intellimatch/packages/intellimatch-packages.yml
  title: ''
  type: Packages
  url: packages/intellimatch-packages.yml
- group: agent
  href: https://artifacts.apis.io/intellimatch/llms/intellimatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intellimatch-llms.txt
coverage:
  checked: '2026-09-13'
  detail: 'FIS ships IntelliMatch — renamed FIS Data Integrity Manager — as an end-user enterprise reconciliation application with no developer program of its own: the live product page offers brochures and "Connect with sales" and links to no reference, spec or portal, while the URL this record previously carried as its Website is now a hard 404 after the rename.'
  evidence:
  - status: 200
    url: https://www.fisglobal.com/products/fis-data-integrity-manager
  - status: 404
    url: https://www.fisglobal.com/en/products/intellimatch-reconciliation-software
  - status: 403
    url: https://codeconnect.fisglobal.com/fisccp/apisbytag
  - status: 200
    url: https://fisglobal.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: IntelliMatch is a transaction and account reconciliation platform originally developed by SunGard, now offered by FIS, and since renamed FIS Data Integrity Manager. It performs account-level balance and transaction proofing at high volume and drives review, approval, exception management and escalation through an integrated workflow engine, so financial institutions and corporates can reconcile cash, securities and intercompany activity and track data integrity centrally. The product is SWIFT-accredited, embeds machine learning through an AI Virtual Reconciler, and is sold either customer-hosted or as the FIS Optimized Reconciliation Service (formerly Managed Reconciliation Service). FIS publishes no developer program, documentation, OpenAPI or any other machine-readable contract for it; integration is arranged commercially. FIS's public API marketplace, Code Connect, carries a different product line and is profiled separately.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intellimatch.png
layout: provider
modified: '2026-10-06'
name: IntelliMatch
nav: Providers
network: true
overview: 'IntelliMatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Reconciliation, Financial Services, Matching, Exception Management, and Banking.


  IntelliMatch''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: IntelliMatch Plans Pricing
  plan_count: 0
  slug: intellimatch-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: IntelliMatch Rate Limits
  slug: intellimatch-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 20.4
      score: 15.5
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 8.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intellimatch/intellimatch-2026-10-11T190614.png
security:
- kind: domain-security
  name: IntelliMatch Domain Security
  slug: intellimatch-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: IntelliMatch Vulnerability Disclosure
  slug: intellimatch-vulnerability-disclosure
  summary_line: Bugcrowd
slug: intellimatch
tags:
- Reconciliation
- Financial Services
- Matching
- Exception Management
- Banking
- Treasury
- SWIFT
- Data Integrity
website: https://www.fisglobal.com/products/fis-data-integrity-manager
---
