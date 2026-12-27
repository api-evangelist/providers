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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/squid-energy/well-known/squid-energy-squid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squid-energy-squid-security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.squid.energy/security
- group: agent
  href: https://artifacts.apis.io/squid-energy/llms/squid-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/squid-energy-llms.txt
- group: auth
  href: https://artifacts.apis.io/squid-energy/well-known/squid-energy-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squid-energy-www-security.txt
- group: auth
  href: https://artifacts.apis.io/squid-energy/well-known/squid-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squid-energy-security.txt
- group: agent
  href: https://artifacts.apis.io/squid-energy/well-known/squid-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/squid-energy-well-known.yml
- group: other
  href: https://artifacts.apis.io/squid-energy/hosts/squid-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/squid-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/squid-energy/vendors/squid-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/squid-energy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.squid.energy/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.squid.energy/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.squid.energy/privacy-policy
- group: auth
  href: https://artifacts.apis.io/squid-energy/security/squid-energy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/squid-energy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/squid-energy/security/squid-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/squid-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/squid-energy/security/squid-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squid-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squid.energy
- group: other
  href: https://artifacts.apis.io/squid-energy/compliance/squid-energy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/squid-energy-compliance.yml
coverage:
  checked: '2026-10-29'
  detail: The documentation site https://www.squid.energy returns a JavaScript‑rendered page that cannot be parsed for a machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.squid.energy
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Squid provides a model repository for power‑system planning, enabling engineers and agents to validate, analyse and publish interconnected models, scenarios and decisions. Backed by Y Combinator and partners, Squid connects tools like PowerFactory, PSS®E, IPSI, CYME and ETAP into a governed source, improving grid planning efficiency and transparency.
image: https://squid.energy/og.png
layout: provider
modified: '2026-10-29'
name: Squid
nav: Providers
network: true
overview: Squid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Power Systems, Modeling, and Grid Planning.
random_paper: 5
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 13.2
      score: 22.3
      weight: 0.15
    base: 14.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/squid-energy/squid-energy-2026-11-03T143700.png
security:
- kind: domain-security
  name: Squid Domain Security
  slug: squid-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Squid Vulnerability Disclosure
  slug: squid-energy-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Squid Trust Center
  slug: squid-energy-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: squid-energy
tags:
- Company
- Energy
- Power Systems
- Modeling
- Grid Planning
website: https://squid.energy
---
