---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PikaSim Agentic Access
  operation_count: 4
  slug: pikasim-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://pikasim.com/api
  baseurl_source: declared
  description: Country-specific packages
  name: PikaSim Countries API
  slug: pikasim-com-countries-api
- baseURL: https://pikasim.com/api
  baseurl_source: declared
  description: Global packages (120+ countries)
  name: PikaSim Global API
  slug: pikasim-com-global-api
- baseURL: https://pikasim.com/api
  baseurl_source: declared
  description: eSIM package availability and pricing
  name: PikaSim Packages API
  slug: pikasim-com-packages-api
- baseURL: https://pikasim.com/api
  baseurl_source: declared
  description: Regional (multi-country) packages
  name: PikaSim Regions API
  slug: pikasim-com-regions-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/pikasim-com/capabilities/pikasim-com-capability-edges.yml
  title: PikaSim Business Capability Map
  type: CapabilityMap
  url: capabilities/pikasim-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pikasim-com/agentic-access/pikasim-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pikasim-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pikasim-com/plans/pikasim-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pikasim-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pikasim-com/rules/pikasim-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pikasim-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pikasim-com/json-ld/pikasim-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pikasim-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pikasim-com/vocabulary/pikasim-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pikasim-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pikasim-com/data-model/pikasim-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pikasim-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pikasim-com/errors/pikasim-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pikasim-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pikasim-com/conformance/pikasim-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pikasim-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pikasim-com/llms/pikasim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pikasim-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pikasim-com/mcp/pikasim-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pikasim-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pikasim-com/well-known/pikasim-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pikasim-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pikasim-com/hosts/pikasim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pikasim-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pikasim.com/tos
- group: operate
  title: ''
  type: Support
  url: https://pikasim.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://pikasim.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pikasim.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pikasim.com/plans
- group: docs
  title: ''
  type: Documentation
  url: https://pikasim.com/guides
- group: company
  title: ''
  type: Blog
  url: https://pikasim.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://pikasim.com/api-docs-for-ai
- group: auth
  href: https://artifacts.apis.io/pikasim-com/security/pikasim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pikasim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pikasim.com/
created: '2026-11-20'
description: PikaSim provides privacy-focused eSIM data plans for travelers and activists, offering anonymous, no‑signup mobile connectivity across 190+ countries. Users can purchase eSIMs without email, ID, or Google Play, with support for Tor and GrapheneOS devices. The service emphasizes security, anonymity, and ease of use for journalists, NGOs, researchers, and privacy‑conscious travelers.
image: https://pikasim.com/img/social-cards/og-home.png
json_schemas:
- name: PackageListResponse
  property_count: 2
  slug: pikasim-com-package-list-response
jsonld:
- class_count: 3
  name: Pikasim Com Context
  property_count: 24
  slug: pikasim-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at pikasim.com.
  name: PikaSim MCP Server
  slug: pikasim-com-mcp-yml
modified: '2026-11-20'
name: PikaSim
nav: Providers
network: true
overview: 'PikaSim publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Countries API, Global API, Packages API, and 1 more. Tagged areas include Privacy, eSIM, Travel, Anonymity, and Security.


  The PikaSim catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PikaSim''s developer surface includes support, pricing, documentation, engineering blog, API reference, and 18 more developer resources.'
plans:
- name: PikaSim Plans Pricing
  plan_count: 42
  slug: pikasim-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: PikaSim API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: pikasim-com-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 43.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.54
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 61.3
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: PikaSim Domain Security
  slug: pikasim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pikasim-com
tags:
- Privacy
- eSIM
- Travel
- Anonymity
- Security
website: https://pikasim.com/
---
