---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Rampify Agentic Access
  operation_count: 4
  slug: rampify-dev-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.rampify.dev/api
  baseurl_source: declared
  description: Action plan and recommendations
  name: Rampify Action Items API
  slug: rampify-dev-action-items-api
- baseURL: https://www.rampify.dev/api
  baseurl_source: declared
  description: Client management
  name: Rampify Clients API
  slug: rampify-dev-clients-api
- baseURL: https://www.rampify.dev/api
  baseurl_source: declared
  description: Site analysis and management
  name: Rampify Sites API
  slug: rampify-dev-sites-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/rampify-dev/capabilities/rampify-dev-capability-edges.yml
  title: Rampify Business Capability Map
  type: CapabilityMap
  url: capabilities/rampify-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rampify-dev/agentic-access/rampify-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rampify-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rampify-dev/plans/rampify-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rampify-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rampify-dev/rules/rampify-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/rampify-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/rampify-dev/json-ld/rampify-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rampify-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/rampify-dev/vocabulary/rampify-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rampify-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rampify-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rampify-dev/data-model/rampify-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rampify-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/rampify-dev/cli/rampify-dev-cli.yml
  title: ''
  type: CLI
  url: cli/rampify-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/rampify-dev/errors/rampify-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rampify-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rampify-dev/conformance/rampify-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rampify-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rampify-dev/llms/rampify-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rampify-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/rampify-dev/well-known/rampify-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rampify-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/rampify-dev/hosts/rampify-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rampify-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/rampify-dev/vendors/rampify-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rampify-dev-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rampify.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://www.rampify.dev/login
- group: company
  title: ''
  type: Blog
  url: https://www.rampify.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rampify.dev/docs
- group: auth
  href: https://artifacts.apis.io/rampify-dev/authentication/rampify-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rampify-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rampify-dev/security/rampify-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rampify-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rampify.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rampify.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rampify.dev/terms
created: '2026-11-22'
description: Rampify is an AI SEO tool that turns your coding agent into a marketing agent. It provides real keyword data, content specs, and automated verification through a single MCP connection, helping developers improve visibility and automate SEO tasks.
json_schemas:
- name: ActionItemArray
  property_count: 0
  slug: rampify-dev-action-item-array
- name: GroupedView
  property_count: 3
  slug: rampify-dev-grouped-view
- name: RoutingView
  property_count: 6
  slug: rampify-dev-routing-view
- name: SummaryView
  property_count: 3
  slug: rampify-dev-summary-view
jsonld:
- class_count: 4
  name: Rampify Dev Context
  property_count: 22
  slug: rampify-dev-context
layout: provider
modified: '2026-11-22'
name: Rampify
nav: Providers
network: true
overview: 'Rampify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Action Items API, Clients API, and Sites API. Tagged areas include Artificial Intelligence, SEO, Developer Tools, Marketing, and Automation.


  The Rampify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rampify''s developer surface includes CLI, engineering blog, getting-started guide, authentication, pricing, and 19 more developer resources.'
plans:
- name: Rampify Plans Pricing
  plan_count: 3
  slug: rampify-dev-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Rampify API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: rampify-dev-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.02
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 36.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rampify Authentication
  slug: rampify-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rampify Domain Security
  slug: rampify-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: rampify-dev-action-items
  slug: rampify-dev-action-items
  url: https://artifacts.apis.io/rampify-dev/skills/rampify-dev-action-items.md
- name: rampify-dev-analyze-and-poll-site
  slug: rampify-dev-analyze-and-poll-site
  url: https://artifacts.apis.io/rampify-dev/skills/rampify-dev-analyze-and-poll-site.md
slug: rampify-dev
tags:
- Artificial Intelligence
- SEO
- Developer Tools
- Marketing
- Automation
website: https://rampify.dev/
---
