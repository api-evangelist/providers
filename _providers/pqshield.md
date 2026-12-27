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
- group: auth
  title: ''
  type: Compliance
  url: https://pqshield.com/trust-centre/
- group: design
  href: https://artifacts.apis.io/pqshield/conformance/pqshield-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pqshield-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pqshield/security/pqshield-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pqshield-trust-center.yml
- group: other
  href: https://artifacts.apis.io/pqshield/hosts/pqshield-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pqshield-hosts.yml
- group: other
  href: https://artifacts.apis.io/pqshield/vendors/pqshield-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pqshield-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pqshield/security/pqshield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pqshield-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pqshield.com
- group: other
  title: ''
  type: Products
  url: https://pqshield.com/products/
- group: company
  title: ''
  type: Blog
  url: https://pqshield.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://pqshield.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PQShield
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pqshield.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://pqshield.com/team/
- group: company
  title: ''
  type: Careers
  url: https://pqshield.com/careers/
- group: commercial
  title: ''
  type: Legal
  url: https://pqshield.com/security-quality-legal/
coverage:
  checked: '2026-12-24'
  detail: PQShield licenses PQC hardware IP cores and an on-device C library (PQCryptoLib-SDK) through an evaluation program; pqshield.com/products/ documents no web API, content.pqshield.com is HubSpot landing pages, api.pqshield.com does not resolve, and the GitHub org's research repos carry no OpenAPI/AsyncAPI/proto/WSDL.
  evidence:
  - status: 200
    url: https://pqshield.com/products/
  - status: 404
    url: https://content.pqshield.com/
  - status: 403
    url: https://content.pqshield.com/mcp
  - status: 200
    url: https://github.com/PQShield
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: PQShield (PQShield Ltd, Oxford, UK; with PQShield SAS in Paris) develops post-quantum cryptography (PQC) IP for silicon, networks, data centers and edge AI. Its team includes co-authors of the NIST post-quantum standards, and its product line spans PQC hardware IP cores, side-channel-resistant cryptographic coprocessors, firmware and a PQC software SDK, sold as licensable IP with an evaluation program rather than a public web API.
image: https://pqshield.com/wp-content/themes/pqshield/assets/img/logo-dark.png
layout: provider
modified: '2026-12-24'
name: PQShield
nav: Providers
network: true
overview: 'PQShield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Post-Quantum Cryptography, Cryptography, Semiconductors, and Security.


  PQShield''s developer surface includes engineering blog, support, legal docs, and 12 more developer resources.'
plans:
- name: PQShield Plans Pricing
  plan_count: 0
  slug: pqshield-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: PQShield Rate Limits
  slug: pqshield-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.8
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PQShield Domain Security
  slug: pqshield-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PQShield Trust Center
  slug: pqshield-trust-center
  summary_line: ISO 27001, FIPS 140
slug: pqshield
tags:
- Company
- Post-Quantum Cryptography
- Cryptography
- Semiconductors
- Security
- Hardware IP
website: https://pqshield.com
---
