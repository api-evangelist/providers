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
api_count: 1
apis:
- description: API for FMCG Network providing AI‑driven compliance checks for food data.
  name: FMCG Network API
  slug: fmcg-network-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/fmcg-network/security/fmcg-network-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fmcg-network-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/fmcg-network/llms/fmcg-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fmcg-network-llms.txt
- group: auth
  href: https://artifacts.apis.io/fmcg-network/well-known/fmcg-network-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fmcg-network-security.txt
- group: agent
  href: https://artifacts.apis.io/fmcg-network/well-known/fmcg-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fmcg-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/fmcg-network/hosts/fmcg-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fmcg-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/fmcg-network/vendors/fmcg-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fmcg-network-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://fmcg.network/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fmcg.network/privacy
- group: company
  title: ''
  type: Blog
  url: https://fmcg.network/blog
- group: auth
  href: https://artifacts.apis.io/fmcg-network/security/fmcg-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fmcg-network-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fmcg-network/security/fmcg-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fmcg-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fmcg.network/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI or other machine‑readable contract was found; the root /openapi.json returned 404.
  evidence:
  - status: 404
    url: https://fmcg.network/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Connect ChatGPT, Claude, Copilot or your own agent to one MCP endpoint and run US and EU checks on nutrition, recalls, FSMA 204 traceability, FSVP, labelling, allergens and additives. Every answer links to its source. The service provides AI‑driven compliance verification for fast‑moving consumer goods across multiple jurisdictions, integrating USDA and EU food data, GS1 classification, and novel‑food regulations.
image: https://fmcg.network/og.png
layout: provider
modified: '2026-11-08'
name: fmcg.network
nav: Providers
network: true
overview: 'fmcg.network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Food Compliance, Artificial Intelligence, and Data Integration.


  fmcg.network''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fmcg-network/fmcg-network-2026-12-08T210258.png
security:
- kind: domain-security
  name: fmcg.network Domain Security
  slug: fmcg-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: fmcg.network Vulnerability Disclosure
  slug: fmcg-network-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fmcg-network
tags:
- Company
- Consumer Packaged Goods
- Food Compliance
- Artificial Intelligence
- Data Integration
website: https://fmcg.network/
---
