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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://cesara.com/trust
- group: other
  href: https://artifacts.apis.io/cesara/hosts/cesara-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cesara-hosts.yml
- group: other
  href: https://artifacts.apis.io/cesara/vendors/cesara-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cesara-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cesara.com/privacy
- group: auth
  href: https://artifacts.apis.io/cesara/security/cesara-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cesara-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cesara/security/cesara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cesara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cesara.com
coverage:
  checked: '2026-12-14'
  detail: No public API documentation or machine-readable contract was found on cesara.com or api.cesara.com.
  evidence:
  - status: 0
    url: https://api.cesara.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Cesara unifies payer contracts, verifies every transaction, and recovers underpayments with clause-level evidence. It provides a platform where businesses can manage contracts as written, ensure accurate payments, and automate dispute resolution, delivering financial transparency and operational efficiency for payers and payees alike.
layout: provider
modified: '2026-12-13'
name: Cesara
nav: Providers
network: true
overview: Cesara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Contracts, Payments, and Automation.
random_paper: 23
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.4
      facet: regulatory
      mean: 19.5
      score: 10.2
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cesara Domain Security
  slug: cesara-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Cesara Trust Center
  slug: cesara-trust-center
  summary_line: SOC 2, HIPAA
slug: cesara
tags:
- Company
- Fintech
- Contracts
- Payments
- Automation
website: https://cesara.com
---
