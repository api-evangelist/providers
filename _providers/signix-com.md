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
  href: https://artifacts.apis.io/signix-com/hosts/signix-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signix-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/signix-com/vendors/signix-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signix-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/signix-com/security/signix-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signix-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signix.com/
- group: operate
  title: ''
  type: DeveloperCommunity
  url: https://www.signix.com/devcommunity
- group: company
  title: ''
  type: Blog
  url: https://www.signix.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.signix.com/flexible-digital-signature-api
coverage:
  checked: '2026-10-21'
  detail: The provider's documentation page does not expose any machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://www.signix.com/flexible-digital-signature-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: SIGNiX provides digital signature solutions that enable companies to offer legally enforceable electronic documents and remote online notarization. Their platform includes a flexible API for integration, compliance with regulations such as 21 CFR Part 11, and features like fraud alerts and customizable workflows, serving industries from finance to healthcare.
layout: provider
modified: '2026-10-21'
name: SIGNiX
nav: Providers
network: true
overview: 'SIGNiX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Signature, Compliance, and Remote Notarization.


  SIGNiX''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 5.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/signix-com/signix-com-2026-11-03T143213.png
security:
- kind: domain-security
  name: SIGNiX Domain Security
  slug: signix-com-domain-security
  summary_line: DMARC
slug: signix-com
tags:
- Company
- Digital Signature
- Compliance
- Remote Notarization
website: https://signix.com/
---
