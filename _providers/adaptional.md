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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Adaptional provides adaptive technology solutions via APIs. Documentation is not publicly machine‑readable.
  name: Adaptional API
  slug: adaptional-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.adaptional.com/security
- group: agent
  href: https://artifacts.apis.io/adaptional/well-known/adaptional-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adaptional-well-known.yml
- group: other
  href: https://artifacts.apis.io/adaptional/hosts/adaptional-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adaptional-hosts.yml
- group: other
  href: https://artifacts.apis.io/adaptional/vendors/adaptional-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adaptional-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adaptional.com/terms-of-services/
- group: auth
  title: ''
  type: Security
  url: https://www.adaptional.com/security/
- group: company
  title: ''
  type: Blog
  url: https://www.adaptional.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Adaptional
- group: auth
  href: https://artifacts.apis.io/adaptional/security/adaptional-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adaptional-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adaptional/security/adaptional-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptional-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adaptional.com/
coverage:
  checked: '2026-12-07'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is available despite documentation pages.
  evidence:
  - status: 404
    url: https://api.adaptional.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Adaptional is a Y‑Combinator‑backed startup focused on providing adaptive technology solutions that help businesses dynamically adjust their digital experiences. The company builds a platform that leverages real‑time data to personalize user interfaces, optimize performance, and integrate seamlessly with existing services. By offering APIs that enable developers to implement context‑aware features, Adaptional aims to accelerate innovation and improve customer engagement across web and mobile applications.
image: https://www.adaptional.com/share.png
layout: provider
modified: '2026-12-06'
name: Adaptional
nav: Providers
network: true
overview: 'Adaptional is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Adaptive, Platform, and Y Combinator.


  Adaptional''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adaptional/adaptional-2026-12-08T091006.png
security:
- kind: domain-security
  name: Adaptional Domain Security
  slug: adaptional-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Adaptional Trust Center
  slug: adaptional-trust-center
  summary_line: SOC 2
slug: adaptional
tags:
- Company
- Adaptive
- Platform
- Y Combinator
website: https://www.adaptional.com/
---
