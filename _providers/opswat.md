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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/opswat/a2a/opswat-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/opswat-a2a.yml
- group: auth
  href: https://artifacts.apis.io/opswat/well-known/opswat-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opswat-trust-security.txt
- group: agent
  href: https://artifacts.apis.io/opswat/well-known/opswat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opswat-well-known.yml
- group: other
  href: https://artifacts.apis.io/opswat/hosts/opswat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opswat-hosts.yml
- group: other
  href: https://artifacts.apis.io/opswat/vendors/opswat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opswat-vendors.yml
- group: build
  href: https://artifacts.apis.io/opswat/packages/opswat-packages.yml
  title: ''
  type: SDKs
  url: packages/opswat-packages.yml
- group: build
  href: https://artifacts.apis.io/opswat/packages/opswat-packages.yml
  title: ''
  type: Packages
  url: packages/opswat-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.opswat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opswat.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OPSWAT
- group: auth
  href: https://artifacts.apis.io/opswat/security/opswat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opswat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opswat.com/
created: '2026-12-17'
description: Opswat provides cybersecurity solutions for critical infrastructure, offering products such as MetaDefender Platform, ICAP Server, and Cloud Security. The company focuses on protecting IT and OT environments through advanced threat detection, file sanitization, and secure data transfer. Opswat serves enterprises, governments, and service providers with a portfolio that includes file security, storage security, and zero‑trust access solutions.
layout: provider
modified: '2026-12-17'
name: Opswat
nav: Providers
network: true
overview: 'Opswat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Infrastructure, Threat Detection, File Security, and OT.


  Opswat''s developer surface includes documentation and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opswat Domain Security
  slug: opswat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opswat
tags:
- Cybersecurity
- Infrastructure
- Threat Detection
- File Security
- OT
website: https://www.opswat.com/
---
