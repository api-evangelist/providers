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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/qnap/well-known/qnap-qnap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qnap-qnap-security.txt
- group: design
  href: https://artifacts.apis.io/qnap/conformance/qnap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qnap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qnap/llms/qnap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qnap-llms.txt
- group: auth
  href: https://artifacts.apis.io/qnap/well-known/qnap-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qnap-www-security.txt
- group: auth
  href: https://artifacts.apis.io/qnap/well-known/qnap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qnap-security.txt
- group: agent
  href: https://artifacts.apis.io/qnap/well-known/qnap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qnap-well-known.yml
- group: other
  href: https://artifacts.apis.io/qnap/hosts/qnap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qnap-hosts.yml
- group: other
  href: https://artifacts.apis.io/qnap/vendors/qnap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qnap-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.qnap.com/en-us/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qnap.com/en-us/software/qvr-pro/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.qnap.com/go/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.qnap.com/go/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.qnap.com/en-us/release-notes/
- group: docs
  title: ''
  type: APIReference
  url: https://www.qnap.com/go/reference/
- group: auth
  href: https://artifacts.apis.io/qnap/security/qnap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qnap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qnap/security/qnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qnap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qnap.com/
coverage:
  checked: '2026-10-28'
  detail: Developer documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.qnap.com/en-us/developer/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: QNAP Systems, Inc. provides secure, intelligent data and storage solutions, including network attached storage (NAS), high‑availability systems, networking, edge AI servers, video surveillance, and myQNAPcloud services. Their products accelerate workflows, protect data, and strengthen IT/OT resilience for enterprises and consumers worldwide.
image: https://www.qnap.com/assets/img/logo/defualt-sharing.png?v=3
layout: provider
modified: '2026-10-28'
name: QNAP
nav: Providers
network: true
overview: 'QNAP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, NAS, Enterprise, and Cloud.


  QNAP''s developer surface includes pricing, changelog, API reference, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 17.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qnap/qnap-2026-11-03T141753.png
security:
- kind: domain-security
  name: QNAP Domain Security
  slug: qnap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: QNAP Vulnerability Disclosure
  slug: qnap-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: qnap
tags:
- Company
- Storage
- NAS
- Enterprise
- Cloud
website: https://qnap.com/
---
