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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fabricakraft-com/llms/fabricakraft-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fabricakraft-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fabricakraft-com/well-known/fabricakraft-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fabricakraft-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fabricakraft-com/hosts/fabricakraft-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fabricakraft-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fabricakraft-com/vendors/fabricakraft-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fabricakraft-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fabricakraft.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fabricakraft.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.fabricakraft.com/pages/press
- group: auth
  href: https://artifacts.apis.io/fabricakraft-com/security/fabricakraft-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabricakraft-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fabricakraft.com
coverage:
  checked: '2026-12-08'
  detail: The documented MCP endpoint https://www.fabricakraft.com/api/ucp/mcp returns 404 and provides no machine‑readable contract.
  evidence:
  - status: 404
    url: https://www.fabricakraft.com/api/ucp/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-08'
description: Fabrica Kraft is a custom cushions retailer offering made‑to‑size indoor and outdoor cushions. The company sells a wide range of products including outdoor patio cushions, indoor sofa cushions, custom foam, and decorative pillows. Their e‑commerce platform provides a UCP commerce MCP endpoint for programmatic ordering and product configuration.
image: https://www.fabricakraft.com/cdn/shop/files/FK-Banner-1.webp?crop=center&height=630&v=1791042727&width=1200
layout: provider
modified: '2026-12-08'
name: Fabrica Kraft
nav: Providers
network: true
overview: Fabrica Kraft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Custom Cushions, Outdoor, and Indoor.
random_paper: 12
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fabrica Kraft Domain Security
  slug: fabricakraft-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fabricakraft-com
tags:
- Company
- E-Commerce
- Custom Cushions
- Outdoor
- Indoor
website: https://www.fabricakraft.com
---
