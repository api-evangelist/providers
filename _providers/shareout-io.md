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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/shareout-io/security/shareout-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/shareout-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/shareout-io/llms/shareout-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shareout-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/shareout-io/well-known/shareout-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shareout-io-security.txt
- group: agent
  href: https://artifacts.apis.io/shareout-io/well-known/shareout-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shareout-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/shareout-io/hosts/shareout-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shareout-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/shareout-io/vendors/shareout-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shareout-io-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://shareout.io/console
- group: auth
  href: https://artifacts.apis.io/shareout-io/security/shareout-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shareout-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shareout-io/security/shareout-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shareout-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shareout.io/
- group: operate
  title: ''
  type: Support
  url: https://shareout.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shareout.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shareout.io/terms
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.shareout.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Shareout provides a platform that lets users share AI‑generated work, such as proposals, reports, and presentations, via shareable links. Users can control access, set expirations, and collect feedback, all without requiring recipients to have an AI account. The service includes templates, version tracking, and analytics on link usage, aiming to streamline collaboration between agents and human stakeholders.
image: https://shareout.io/assets/shareout-preview-v1.png
layout: provider
modified: '2026-11-24'
name: Shareout
nav: Providers
network: true
overview: 'Shareout is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Sharing, and Platform.


  Shareout''s developer surface includes sandbox, support, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shareout Domain Security
  slug: shareout-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Shareout Vulnerability Disclosure
  slug: shareout-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shareout-io
tags:
- Company
- Artificial Intelligence
- Collaboration
- Sharing
- Platform
website: https://shareout.io/
---
