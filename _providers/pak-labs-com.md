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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/pak-labs-com/rules/pak-labs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pak-labs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pak-labs-com/json-ld/pak-labs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pak-labs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pak-labs-com/vocabulary/pak-labs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pak-labs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pak-labs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pak-labs-com/data-model/pak-labs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pak-labs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pak-labs-com/errors/pak-labs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pak-labs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pak-labs-com/conformance/pak-labs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pak-labs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pak-labs-com/llms/pak-labs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pak-labs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pak-labs-com/mcp/pak-labs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pak-labs-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pak-labs-com/well-known/pak-labs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pak-labs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pak-labs-com/hosts/pak-labs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pak-labs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pak-labs-com/vendors/pak-labs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pak-labs-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pak-labs-com/security/pak-labs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pak-labs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pak-labs.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pak-labs.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pak-labs.com/terms
coverage:
  checked: '2026-11-20'
  detail: OpenAPI spec at https://api.pak-labs.com/openapi.json appears unrelated to Pak Labs, so ownership cannot be verified.
  evidence:
  - status: 200
    url: https://api.pak-labs.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Pak Labs is a California‑based boutique agency that builds one‑page websites and practical automations for small businesses. They offer starter website packages starting at $500, along with AI‑native workflow integrations and custom development. The company emphasizes hands‑on collaboration, handling everything from design to hand‑off, and provides ongoing hosting, domain, and support services. Their focus is on reducing busywork for clients through streamlined, automated solutions.
image: https://pak-labs.com/opengraph-image?f19c2b8841d7e1af
jsonld:
- class_count: 2
  name: Pak Labs Com Context
  property_count: 6
  slug: pak-labs-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pak-labs.com.
  name: Pak Labs MCP Server
  slug: pak-labs-com-mcp-yml
modified: '2026-11-20'
name: Pak Labs
nav: Providers
network: true
overview: 'Pak Labs publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Web Development, Automation, Small Business, Software-as-a-Service, and California.


  The Pak Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Pak Labs API Rules
  rule_count: 34
  severity_counts:
    error: 29
    hint: 0
    info: 4
    warn: 1
  slug: pak-labs-com-rules
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 14.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 1.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Pak Labs Domain Security
  slug: pak-labs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-catalog
  slug: pak-labs-com-get-catalog
  url: https://artifacts.apis.io/pak-labs-com/skills/pak-labs-com-get-catalog.md
slug: pak-labs-com
tags:
- Web Development
- Automation
- Small Business
- Software-as-a-Service
- California
website: https://pak-labs.com/
---
