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
- description: API for Raidatech services as described in the developer portal.
  name: Raidatech API
  slug: raidatech-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/raidatech/hosts/raidatech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/raidatech-hosts.yml
- group: other
  href: https://artifacts.apis.io/raidatech/vendors/raidatech-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/raidatech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raidatech.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raidatech.com/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://dev.raidatech.com/
- group: auth
  href: https://artifacts.apis.io/raidatech/security/raidatech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raidatech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raidatech.com
coverage:
  checked: '2026-12-20'
  detail: Developer portal at https://dev.raidatech.com/ provides documentation but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://dev.raidatech.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: RAIDAtech provides authentication infrastructure for the AI era, offering a patented Redundant Array of Independent Detection Agents (RAIDA) that secures data storage, transfer, and digital token creation. Their solutions target AI supply‑chain security, CBDCs, energy‑efficient digital currencies, and private communications, emphasizing quantum‑safe, scalable, and low‑energy technology. The company positions itself as a post‑blockchain alternative, aiming to protect data integrity across cloud environments.
image: https://raidatech.com/assets/images/og.jpg
layout: provider
modified: '2026-12-20'
name: Raidatech
nav: Providers
network: true
overview: 'Raidatech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Authentication, Security, Data Provenance, and Blockchain.


  Raidatech''s developer surface includes documentation and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raidatech Domain Security
  slug: raidatech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: raidatech
tags:
- Artificial Intelligence
- Authentication
- Security
- Data Provenance
- Blockchain
website: https://raidatech.com
---
