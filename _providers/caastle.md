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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/caastle/security/caastle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caastle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caastle.com
coverage:
  checked: '2026-08-08'
  detail: CaaStle filed Chapter 7 in June 2025 and liquidated; caastle.com no longer belongs to the company and now 301s every path — /openapi.json, every /.well-known/ path and a nonsense control path alike — to an unrelated Indonesian-language site that answers 200 with one byte-identical HTML page, none of the archived api-*.caastle.com tenant hosts still resolve in DNS, and 6,000 Wayback records for the domain contain no developer, docs, or specification path.
  evidence:
  - status: 301
    url: https://caastle.com/
  - status: 301
    url: https://caastle.com/openapi.json
  - status: 301
    url: https://caastle.com/.well-known/agent-card.json
  - status: 301
    url: https://www.caastle.com/.well-known/security.txt
  reason: defunct
  state: none
created: '2026-08-08'
description: 'CaaStle Inc. was a New York based business-to-business "Clothing-as-a-Service" company that built white-label clothing rental, subscription and resale infrastructure for apparel retailers, operating tenant-branded storefronts and reverse-logistics for partner brands rather than selling directly to consumers. The company collapsed in 2025: its board confirmed financial distress and furloughed staff in April 2025, and it filed for Chapter 7 bankruptcy in the District of Delaware on 20 June 2025 (case 25-11187), electing liquidation over reorganization. Founder and chief executive Christine Hunsicker resigned amid allegations of fabricated financial disclosures and later pleaded guilty to a fraud scheme prosecutors valued in the hundreds of millions of dollars. CaaStle never operated a public developer program, and the caastle.com domain has since passed out of the company''s control.'
layout: provider
modified: '2026-09-15'
name: CaaStle
nav: Providers
network: true
overview: CaaStle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Fashion, E-Commerce, and Subscription.
random_paper: 13
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caastle/caastle-2026-09-02T144957.png
security:
- kind: domain-security
  name: CaaStle Domain Security
  slug: caastle-domain-security
  summary_line: TLSv1.3
slug: caastle
tags:
- Company
- Retail
- Fashion
- E-Commerce
- Subscription
- Rentals
- Logistics
- Defunct
website: https://caastle.com
---
