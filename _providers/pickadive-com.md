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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API and MCP for developers as documented on the developer portal.
  name: PickADive API
  slug: pickadive-api
- description: 'PickADive API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PickADive API
  slug: pickadive-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/pickadive-com/rules/pickadive-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pickadive-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pickadive-com/vocabulary/pickadive-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pickadive-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pickadive-com/conformance/pickadive-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pickadive-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pickadive-com/llms/pickadive-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pickadive-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pickadive-com/mcp/pickadive-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pickadive-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/pickadive-com/hosts/pickadive-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pickadive-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pickadive-com/vendors/pickadive-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pickadive-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pickadive.com/trust
- group: start
  title: ''
  type: Login
  url: https://pickadive.com/login
- group: auth
  href: https://artifacts.apis.io/pickadive-com/security/pickadive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pickadive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pickadive.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pickadive.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pickadive.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pickadive.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://pickadive.com/contact
coverage:
  checked: '2026-11-21'
  detail: Developer portal pages are JavaScript‑rendered and no machine‑readable OpenAPI or other contract could be found.
  evidence:
  - status: 200
    url: https://pickadive.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PickADive is a free, agency‑neutral scuba dive‑site directory offering maps, conditions, and planning tools for over 4,600 public dive sites worldwide. It aggregates data from OpenStreetMap, Wikidata, NOAA, GBIF, and Open‑Meteo, providing depth, access, difficulty, forecasts, and historical seasonality to help divers assess conditions before diving.
image: https://pickadive.com/opengraph-image?f4b66c472965e795
layout: provider
mcp_servers:
- description: Remote MCP server at pickadive.com.
  name: PickADive MCP Server
  slug: pickadive-com-mcp-yml
modified: '2026-11-20'
name: PickADive
nav: Providers
network: true
overview: 'PickADive is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Scuba, Dive, Marine, Mapping, and Conditions.


  The PickADive catalog on APIs.io includes 1 Spectral governance ruleset.


  PickADive''s developer surface includes documentation and 14 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: PickADive API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: pickadive-com-rules
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PickADive Domain Security
  slug: pickadive-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pickadive-com
tags:
- Scuba
- Dive
- Marine
- Mapping
- Conditions
website: https://pickadive.com/
---
