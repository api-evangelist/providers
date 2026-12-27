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
- group: agent
  href: https://artifacts.apis.io/xiasma/llms/xiasma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xiasma-llms.txt
- group: other
  href: https://artifacts.apis.io/xiasma/hosts/xiasma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xiasma-hosts.yml
- group: other
  href: https://artifacts.apis.io/xiasma/vendors/xiasma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xiasma-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xiasma
- group: auth
  href: https://artifacts.apis.io/xiasma/security/xiasma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xiasma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xiasma.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xiasma.com/privacy.html
- group: operate
  title: ''
  type: Contact
  url: https://www.xiasma.com/contact.html
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s website; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://www.xiasma.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Xiasma Limited is a UK software development company founded in 2002, specializing in building precise, reliable web applications for complex scientific, health, data, and operational domains. With over two decades of experience, Xiasma creates its own products such as Evagene and offers custom solutions that transform specialist workflows into robust, maintainable software platforms, serving sectors including public health, genetics, and enterprise operations.
image: https://www.xiasma.com/assets/img/og-default.png
layout: provider
modified: '2026-12-14'
name: Xiasma
nav: Providers
network: true
overview: Xiasma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Science, Health, and Data.
random_paper: 3
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 12.1
      score: 4.1
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xiasma Domain Security
  slug: xiasma-domain-security
  summary_line: TLSv1.3 · DMARC
slug: xiasma
tags:
- Company
- Software
- Science
- Health
- Data
website: https://www.xiasma.com
---
