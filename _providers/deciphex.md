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
- group: other
  href: https://artifacts.apis.io/deciphex/hosts/deciphex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deciphex-hosts.yml
- group: other
  href: https://artifacts.apis.io/deciphex/vendors/deciphex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deciphex-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.deciphex.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deciphex.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.deciphex.com/news
- group: auth
  href: https://artifacts.apis.io/deciphex/security/deciphex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deciphex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deciphex.com
- group: other
  href: https://artifacts.apis.io/deciphex/privacy/deciphex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deciphex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deciphex/compliance/deciphex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deciphex-compliance.yml
coverage:
  checked: '2026-10-22'
  detail: OpenAPI spec not found at https://api.deciphex.com/openapi.json (no response)
  evidence:
  - status: 0
    url: https://api.deciphex.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: Deciphex builds a global network of AI‑empowered pathologists using its CipherX engine to provide precise, accessible pathology diagnostics. The platform aims to reduce wait times, improve drug development, and democratize high‑quality pathology services worldwide, leveraging artificial intelligence to assist clinicians and researchers.
image: https://cdn.prod.website-files.com/66fa983bd1cac285a7ea821b/670f7579c85728f342c54ec6_Deciphex_Open%20Graph.avif
layout: provider
modified: '2026-10-22'
name: Deciphex
nav: Providers
network: true
overview: Deciphex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Pathology, Healthcare, and Diagnostics.
random_paper: 2
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 9.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deciphex/deciphex-2026-11-03T130419.png
security:
- kind: domain-security
  name: Deciphex Domain Security
  slug: deciphex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deciphex
tags:
- Company
- Artificial Intelligence
- Pathology
- Healthcare
- Diagnostics
website: https://www.deciphex.com
---
