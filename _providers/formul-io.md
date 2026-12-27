---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Formul.io Agentic Access
  operation_count: 11
  slug: formul-io-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) at https://api.formul.io/mcp, OAuth 2.1 protected, exposing Formul.io recipe, ingredient, calculation, inventory and collection tools to AI assistants such as Claud
  name: Formul.io MCP Server
  slug: formul-io-mcp-server
- baseURL: https://api.formul.io/api/v1
  baseurl_source: declared
  description: The calculators API from Formul.io, for calculators.
  name: Formul.io Calculators API
  slug: formul-io-calculators-api
- baseURL: https://api.formul.io/api/v1
  baseurl_source: declared
  description: The ingredients API from Formul.io, for ingredients.
  name: Formul.io Ingredients API
  slug: formul-io-ingredients-api
- baseURL: https://api.formul.io/api/v1
  baseurl_source: declared
  description: The public API from Formul.io, for public.
  name: Formul.io Public API
  slug: formul-io-public-api
- baseURL: https://api.formul.io/api/v1
  baseurl_source: declared
  description: The recipes API from Formul.io, for recipes.
  name: Formul.io Recipes API
  slug: formul-io-recipes-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/formul-io/agentic-access/formul-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formul-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/formul-io/rate-limits/formul-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/formul-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/formul-io/plans/formul-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formul-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formul-io/rules/formul-io-rules.yml
  title: ''
  type: Spectral
  url: rules/formul-io-rules.yml
- group: design
  href: https://artifacts.apis.io/formul-io/vocabulary/formul-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formul-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formul-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formul-io/conventions/formul-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/formul-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/formul-io/scopes/formul-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/formul-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/formul-io/lifecycle/formul-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/formul-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/formul-io/lifecycle/formul-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/formul-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/formul-io/conformance/formul-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formul-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/formul-io/overlays/formul-io-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/formul-io-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/formul-io/llms/formul-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formul-io-llms.txt
- group: build
  href: https://artifacts.apis.io/formul-io/mcp/formul-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/formul-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/formul-io/mcp/formul-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/formul-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/formul-io/well-known/formul-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formul-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/formul-io/hosts/formul-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/formul-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/formul-io/integrations/formul-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/formul-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/formul-io/vendors/formul-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/formul-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.formul.io
- group: docs
  title: ''
  type: APIReference
  url: https://formul.io/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/formul-io/authentication/formul-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formul-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/formul-io/security/formul-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formul-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formul.io/
- group: docs
  title: ''
  type: Documentation
  url: https://formul.io/mcp/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://formul.io/mcp
- group: other
  title: ''
  type: KnowledgeBase
  url: https://formul.io/knowledge
- group: commercial
  title: ''
  type: Pricing
  url: https://formul.io/#pricing
- group: company
  title: ''
  type: About
  url: https://formul.io/about
- group: operate
  title: ''
  type: Support
  url: https://formul.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formul.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formul.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://formul.io/llms.txt
created: '2026-12-25'
description: Formul.io is a confectionery formulation platform that calculates water activity (Aw) and estimated shelf life for fillings such as ganache, caramel, pâte de fruit, nougat, mousse, ice cream and dragée from a recipe's ingredients and grams, with sugar/fat balancing (POD/PAC), scaling, costing and a curated ingredient catalogue backed by USDA FoodData Central and CIQUAL reference foods. It offers a web app, mobile apps and a remote MCP server so AI assistants such as Claude and ChatGPT can run its calculators. Formul.io is provided by Yauheni Padniuk, a sole trader registered in CEIDG, Kraków, Poland.
image: https://formul.io/og-image.png
layout: provider
mcp_servers:
- description: Professional confectionery formulation engine. Calculate water activity, simulate ingredient changes, diagnose recipes, find ingredient substitutes, get shelf life predictions. Covers ganache, caramel
  name: Formul.io MCP Server
  slug: formul-io
modified: '2026-12-25'
name: Formul.io
nav: Providers
network: true
overview: 'Formul.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Calculators API, Ingredients API, Public API, and 2 more. Tagged areas include Company, Confectionery, Food Science, Recipe Formulation, and Water Activity.


  The Formul.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Formul.io''s developer surface includes API reference, authentication, documentation, getting-started guide, pricing, support, and 27 more developer resources.'
plans:
- name: Formul.io Plans Pricing
  plan_count: 2
  slug: formul-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Formul.io Rate Limits
  slug: formul-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Formul.io API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: formul-io-rules
scopes:
- name: Formul.io Scopes
  scope_count: 9
  slug: formul-io-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.23
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Formul.io Authentication
  slug: formul-io-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Formul.io Domain Security
  slug: formul-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: browse-ingredient-catalogue
  slug: formul-io-browse-ingredient-catalogue
  url: https://artifacts.apis.io/formul-io/skills/formul-io-browse-ingredient-catalogue.md
- name: calculate-water-activity
  slug: formul-io-calculate-water-activity
  url: https://artifacts.apis.io/formul-io/skills/formul-io-calculate-water-activity.md
- name: create-and-calculate-recipe
  slug: formul-io-create-and-calculate-recipe
  url: https://artifacts.apis.io/formul-io/skills/formul-io-create-and-calculate-recipe.md
slug: formul-io
tags:
- Company
- Confectionery
- Food Science
- Recipe Formulation
- Water Activity
- Shelf Life
- MCP
- Food and Beverage
website: https://formul.io/
---
