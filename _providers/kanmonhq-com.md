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
- group: design
  href: https://artifacts.apis.io/kanmonhq-com/conformance/kanmonhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kanmonhq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kanmonhq-com/llms/kanmonhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kanmonhq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kanmonhq-com/hosts/kanmonhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanmonhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanmonhq-com/vendors/kanmonhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanmonhq-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kanmon.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kanmon.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/kanmonhq-com/security/kanmonhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanmonhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kanmonhq.com
- group: commercial
  href: https://artifacts.apis.io/kanmonhq-com/terms/kanmonhq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kanmonhq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kanmonhq-com/privacy/kanmonhq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kanmonhq-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kanmonhq-com/eligibility/kanmonhq-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kanmonhq-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kanmonhq-com/data-license/kanmonhq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kanmonhq-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.kanmonhq.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Kanmon provides embedded working capital financing that integrates via a single API into software platforms used by business customers. The service offers term loans, revolving lines, invoice financing, buyer financing, and revenue‑based financing, with underwriting, compliance, and servicing handled by Kanmon. Platform partners earn revenue share on each dollar originated, while their customers receive capital within the product they already use.
layout: provider
modified: '2026-10-22'
name: Kanmon
nav: Providers
network: true
overview: Kanmon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Embedded Financing, Working Capital, API Integration, Business Loans, and Invoice Financing.
random_paper: 25
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kanmonhq-com/kanmonhq-com-2026-11-03T134308.png
security:
- kind: domain-security
  name: Kanmon Domain Security
  slug: kanmonhq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kanmonhq-com
tags:
- Embedded Financing
- Working Capital
- API Integration
- Business Loans
- Invoice Financing
- Revenue-Based Financing
- Marketplace financing
website: https://www.kanmonhq.com
---
