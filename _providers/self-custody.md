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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation not publicly machine-readable; provider offers guides for self-custody of cryptocurrency.
  name: Self Custody API
  slug: self-custody-api-2
- description: Self-Custody API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Self-Custody API
  slug: self-custody-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/self-custody/rules/self-custody-rules.yml
  title: ''
  type: Spectral
  url: rules/self-custody-rules.yml
- group: design
  href: https://artifacts.apis.io/self-custody/vocabulary/self-custody-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/self-custody-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/self-custody/conformance/self-custody-conformance.yml
  title: ''
  type: Conformance
  url: conformance/self-custody-conformance.yml
- group: other
  href: https://artifacts.apis.io/self-custody/hosts/self-custody-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/self-custody-hosts.yml
- group: other
  href: https://artifacts.apis.io/self-custody/vendors/self-custody-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/self-custody-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://selfcustody.io/guides/quickstart.html
- group: auth
  href: https://artifacts.apis.io/self-custody/security/self-custody-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/self-custody-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selfcustody.io/
created: '2026-12-21'
description: Self-Custody provides a self-custody solution for managing cryptocurrency assets, offering tools for secure key storage, transaction signing, and portfolio monitoring. The platform emphasizes user control, privacy, and ease of use, enabling individuals to protect their digital wealth without relying on third‑party custodians. Features include hardware‑wallet integration, multi‑signature support, and educational resources for safe crypto handling.
image: https://selfcustody.io/assets/img/social-preview.jpg?v=5
layout: provider
modified: '2026-12-21'
name: Self-Custody
nav: Providers
network: true
overview: 'Self-Custody is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Self-Custody, Security, and Finance.


  The Self-Custody catalog on APIs.io includes 1 Spectral governance ruleset.


  Self-Custody''s developer surface includes getting-started guide and 7 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Self-Custody API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: self-custody-rules
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 13.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Self-Custody Domain Security
  slug: self-custody-domain-security
  summary_line: TLSv1.3 · DMARC
slug: self-custody
tags:
- Company
- Cryptocurrency
- Self-Custody
- Security
- Finance
website: https://selfcustody.io/
---
