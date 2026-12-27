---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Jelly's GraphQL API for costing and kitchen management. Single POST endpoint at api.getjelly.co.uk with bearer-token auth and public introspection; exposes kitchens, ingredients, recipes, dishes, menu
  name: Jelly GraphQL API
  slug: jelly-graphql-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/jelly/security/jelly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jelly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getjelly.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getjelly.co.uk/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getjelly.co.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getjelly.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getjelly.co.uk/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.getjelly.co.uk/support
- group: start
  title: ''
  type: SignUp
  url: https://kitchen.getjelly.co.uk/signup
- group: start
  title: ''
  type: Login
  url: https://kitchen.getjelly.co.uk/signin
- group: auth
  title: ''
  type: Security
  url: https://www.getjelly.co.uk/security
- group: docs
  href: https://artifacts.apis.io/jelly/graphql/jelly-api.graphql
  title: ''
  type: GraphQL
  url: graphql/jelly-api.graphql
- group: auth
  href: https://artifacts.apis.io/jelly/authentication/jelly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jelly-authentication.yml
- group: design
  href: https://artifacts.apis.io/jelly/conventions/jelly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jelly-conventions.yml
- group: design
  href: https://artifacts.apis.io/jelly/errors/jelly-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jelly-error-codes.yml
- group: design
  href: https://artifacts.apis.io/jelly/data-model/jelly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jelly-data-model.yml
- group: build
  href: https://artifacts.apis.io/jelly/packages/jelly-packages.yml
  title: ''
  type: Packages
  url: packages/jelly-packages.yml
- group: design
  href: https://artifacts.apis.io/jelly/components/jelly-components.yml
  title: ''
  type: Components
  url: components/jelly-components.yml
- group: agent
  href: https://artifacts.apis.io/jelly/mcp/jelly-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/jelly-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jelly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jelly/conformance/jelly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jelly-conformance.yml
- group: auth
  href: https://artifacts.apis.io/jelly/security/jelly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jelly-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/jelly/llms/jelly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jelly-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jelly/terms/jelly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jelly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jelly/privacy/jelly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jelly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jelly/eligibility/jelly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jelly-eligibility.yml
created: '2026-07-17'
description: Jelly (getjelly.co.uk) is an all-in-one costing and kitchen-management platform for the hospitality industry - restaurants and professional kitchens. It handles supplier invoice processing, ingredient and recipe costing, gross-profit (GP) analysis, menu and dish management, suppliers, products, purchase orders and stock. Jelly runs a GraphQL API at api.getjelly.co.uk (bearer-authenticated, public introspection, 232 queries and 168 mutations) behind its kitchen web app, and publishes a first-party UI component library (Jelly UI, @getjelly/jelly-ui). Surfaced originally as a Seedcamp portfolio company and enriched here from its live public surface.
image: https://kitchen.getjelly.co.uk/icons/apple-touch-icon.png
layout: provider
modified: '2026-07-19'
name: Jelly
nav: Providers
network: true
overview: 'Jelly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Restaurant, Kitchen Management, and Food Costing.


  Jelly''s developer surface includes documentation, pricing, support, signup flow, authentication, and 20 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 34.2
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jelly/jelly-2026-07-25T223126.png
security:
- kind: authentication
  name: Jelly Authentication
  slug: jelly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Jelly Domain Security
  slug: jelly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jelly Vulnerability Disclosure
  slug: jelly-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Build a menu in Jelly
  slug: jelly-build-a-menu
  url: https://artifacts.apis.io/jelly/skills/jelly-build-a-menu.md
- name: Cost a recipe in Jelly
  slug: jelly-cost-a-recipe
  url: https://artifacts.apis.io/jelly/skills/jelly-cost-a-recipe.md
- name: Process a supplier invoice in Jelly
  slug: jelly-process-supplier-invoice
  url: https://artifacts.apis.io/jelly/skills/jelly-process-supplier-invoice.md
slug: jelly
tags:
- Company
- Hospitality
- Restaurant
- Kitchen Management
- Food Costing
- Recipe Costing
- Invoice Processing
- GraphQL
- Software-as-a-Service
website: https://www.getjelly.co.uk/
---
