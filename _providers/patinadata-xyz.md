---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
api_count: 1
apis:
- description: 'Patina API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Patina API
  slug: patinadata-xyz-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/patinadata-xyz/rules/patinadata-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/patinadata-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/patinadata-xyz/json-ld/patinadata-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/patinadata-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/patinadata-xyz/vocabulary/patinadata-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patinadata-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/patinadata-xyz/data-model/patinadata-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patinadata-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/patinadata-xyz/conformance/patinadata-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patinadata-xyz-conformance.yml
- group: other
  href: https://artifacts.apis.io/patinadata-xyz/hosts/patinadata-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patinadata-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/patinadata-xyz/vendors/patinadata-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patinadata-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/patinadata-xyz/security/patinadata-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patinadata-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patinadata.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://patinadata.xyz/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patinadata.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patinadata.xyz/terms
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://patinadata.xyz/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Patina provides a decentralized proof‑of‑humanity service that scores individuals based on their historic online activity across multiple platforms. By aggregating publicly available signals such as GitHub commits, YouTube uploads, Spotify playlists, and LinkedIn connections, Patina generates a verifiable score indicating how long a person has been active on the internet. The service is free for individuals, offers an open API with no authentication required, and aims to help developers combat bot traffic and Sybil attacks by requiring a human‑score instead of traditional CAPTCHAs.
image: https://patinadata.xyz/opengraph-image?a6a0e3e3e30db76a
json_schemas:
- name: GetApiVerifyUsernameResponse
  property_count: 12
  slug: patinadata-xyz-get-api-verify-username-response
jsonld:
- class_count: 1
  name: Patinadata Xyz Context
  property_count: 12
  slug: patinadata-xyz-context
layout: provider
modified: '2026-11-20'
name: Patina
nav: Providers
network: true
overview: 'Patina is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Decentralized, Human Verification, and Open Source.


  The Patina catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Patina''s developer surface includes documentation and 11 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Patina API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: patinadata-xyz-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 20.7
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Patina Domain Security
  slug: patinadata-xyz-domain-security
  summary_line: TLSv1.3
slug: patinadata-xyz
tags:
- Identity
- Decentralized
- Human Verification
- Open Source
website: https://patinadata.xyz/
---
