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
  title: ''
  type: Security
  url: https://github.com/akutishevsky/nutrition-mcp/security/policy
- group: agent
  href: https://artifacts.apis.io/nutrition-mcp-com/llms/nutrition-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nutrition-mcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/nutrition-mcp-com/well-known/nutrition-mcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nutrition-mcp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/nutrition-mcp-com/well-known/nutrition-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nutrition-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nutrition-mcp-com/hosts/nutrition-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nutrition-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nutrition-mcp-com/vendors/nutrition-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nutrition-mcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nutrition-mcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nutrition-mcp.com/privacy
- group: auth
  href: https://artifacts.apis.io/nutrition-mcp-com/security/nutrition-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nutrition-mcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nutrition-mcp-com/security/nutrition-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrition-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nutrition-mcp.com/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://nutrition-mcp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nutrition MCP is a free, open‑source calorie and macro tracking service that lets users log meals, water, weight and activity by chatting with Claude or ChatGPT. It pulls nutrition data from USDA FoodData Central and Open Food Facts, supports barcode scanning, photo meals, and offers multilingual interfaces. Users can set goals, view trends, and export data, all without installing an app or managing API keys.
image: https://nutrition-mcp.com/og.png
layout: provider
modified: '2026-11-19'
name: Nutrition MCP
nav: Providers
network: true
overview: Nutrition MCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition, Health, Open Source, Artificial Intelligence, and Tracking.
random_paper: 13
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 12.1
      score: 20.8
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.55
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
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nutrition MCP Domain Security
  slug: nutrition-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nutrition MCP Vulnerability Disclosure
  slug: nutrition-mcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nutrition-mcp-com
tags:
- Nutrition
- Health
- Open Source
- Artificial Intelligence
- Tracking
website: https://nutrition-mcp.com/
---
