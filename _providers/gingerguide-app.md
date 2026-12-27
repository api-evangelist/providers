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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gingerguide Agentic Access
  operation_count: 1
  slug: gingerguide-app-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Read‑only catalog of Gingerguide audio walking tours.
  name: Gingerguide City Catalog API
  slug: gingerguide-city-catalog-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/gingerguide-app/agentic-access/gingerguide-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gingerguide-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gingerguide-app/rules/gingerguide-app-rules.yml
  title: ''
  type: Spectral
  url: rules/gingerguide-app-rules.yml
- group: design
  href: https://artifacts.apis.io/gingerguide-app/vocabulary/gingerguide-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gingerguide-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gingerguide-app/conformance/gingerguide-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gingerguide-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gingerguide-app/llms/gingerguide-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gingerguide-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/gingerguide-app/mcp/gingerguide-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gingerguide-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gingerguide-app/well-known/gingerguide-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gingerguide-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/gingerguide-app/hosts/gingerguide-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gingerguide-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/gingerguide-app/vendors/gingerguide-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gingerguide-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/gingerguide-app/packages/gingerguide-app-packages.yml
  title: ''
  type: SDKs
  url: packages/gingerguide-app-packages.yml
- group: build
  href: https://artifacts.apis.io/gingerguide-app/packages/gingerguide-app-packages.yml
  title: ''
  type: Packages
  url: packages/gingerguide-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gingerguide.app/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gingerguide.app/en/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://gingerguide.app/en/whats-new/
- group: docs
  title: ''
  type: APIReference
  url: https://gingerguide.app/developers/
- group: auth
  href: https://artifacts.apis.io/gingerguide-app/security/gingerguide-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gingerguide-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gingerguide.app/
- group: docs
  title: ''
  type: Documentation
  url: https://gingerguide.app/en/
- group: operate
  title: ''
  type: Support
  url: https://gingerguide.app/en/support/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gingerguide.app/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Gingerguide is an AI travel guide app for exploring 275 European cities on foot, offering self‑guided audio tours with over 4,500 narrated sights. Users can ask an AI guide questions in six languages, enjoy full offline mode, and receive personalized recommendations. The platform combines rich multimedia content with real‑time AI assistance to enhance European travel experiences.
image: https://gingerguide.app/icons/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at gingerguide.app.
  name: Gingerguide MCP Server
  slug: gingerguide-app-mcp-yml
modified: '2026-11-10'
name: Gingerguide
nav: Providers
network: true
overview: 'Gingerguide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Artificial Intelligence, Audio Tours, Europe, and Mobile App.


  The Gingerguide catalog on APIs.io includes 1 Spectral governance ruleset.


  Gingerguide''s developer surface includes changelog, API reference, documentation, support, and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Gingerguide API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: gingerguide-app-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 85.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gingerguide-app/gingerguide-app-2026-12-08T212359.png
security:
- kind: domain-security
  name: Gingerguide Domain Security
  slug: gingerguide-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gingerguide-app
tags:
- Travel
- Artificial Intelligence
- Audio Tours
- Europe
- Mobile App
website: https://gingerguide.app/
---
