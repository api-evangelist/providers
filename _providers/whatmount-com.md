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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for WhatMount's mounting specification data and tools.
  name: WhatMount API
  slug: whatmount-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/whatmount-com/llms/whatmount-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whatmount-com-llms.txt
- group: other
  href: https://artifacts.apis.io/whatmount-com/hosts/whatmount-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whatmount-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/whatmount-com/vendors/whatmount-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whatmount-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whatmount.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whatmount.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://whatmount.com/guides/mount-tv-on-brick/
- group: auth
  href: https://artifacts.apis.io/whatmount-com/security/whatmount-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whatmount-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whatmount.com/
coverage:
  checked: '2026-11-28'
  detail: The provider's documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found.
  evidence:
  - status: 200
    url: https://whatmount.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WhatMount provides a comprehensive database of TV VESA mounting specifications, including screw sizes, weight limits, and pattern dimensions for a wide range of TV models and brands. Users can search by model number or browse by brand to find detailed mounting information sourced from manufacturer manuals and user guides. The site also offers tools such as height calculators, fire‑place mounting advice, and compatibility checks for USB‑C monitors and Thunderbolt docks. Operated by Wade Ventures LLC, WhatMount aims to simplify the process of selecting the correct wall mount for any television.
image: https://whatmount.com/og.png
layout: provider
modified: '2026-11-28'
name: WhatMount
nav: Providers
network: true
overview: 'WhatMount is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include TV, Mounting, Tools, Specification, and Consumer.


  WhatMount''s developer surface includes documentation and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WhatMount Domain Security
  slug: whatmount-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: whatmount-com
tags:
- TV
- Mounting
- Tools
- Specification
- Consumer
website: https://whatmount.com/
---
