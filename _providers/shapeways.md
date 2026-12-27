---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Shapeways Agentic Access
  operation_count: 10
  slug: shapeways-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.shapeways.com
  baseurl_source: declared
  description: Shipping options for a destination.
  name: Shapeways Cart API
  slug: shapeways-cart-api
- baseURL: https://api.shapeways.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Shapeways material catalog (40+ materials).
  name: Shapeways Materials API
  slug: shapeways-materials-api
- baseURL: https://api.shapeways.com
  baseurl_source: declared
  conformant_ops: 1
  description: Upload, list, retrieve, and delete 3D models.
  name: Shapeways Models API
  slug: shapeways-models-api
- baseURL: https://api.shapeways.com
  baseurl_source: declared
  conformant_ops: 1
  description: Place and track manufacturing orders.
  name: Shapeways Orders API
  slug: shapeways-orders-api
artifact_total: 15
collections:
- collection_type: open
  name: Shapeways Cart API
  slug: open-shapeways-cart-api
- collection_type: open
  name: Shapeways Cart Materials API
  slug: open-shapeways-materials-api
- collection_type: open
  name: Shapeways Cart Models API
  slug: open-shapeways-models-api
- collection_type: open
  name: Shapeways Cart Orders API
  slug: open-shapeways-orders-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.shapeways.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.shapeways.com/blog/feed
- group: other
  href: https://artifacts.apis.io/shapeways/overlays/shapeways-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shapeways-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.shapeways.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.shapeways.com/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.shapeways.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.shapeways.com/quick-start
- group: operate
  title: ''
  type: Support
  url: https://support.shapeways.com/
- group: company
  title: ''
  type: Blog
  url: https://www.shapeways.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Shapeways
- group: start
  title: ''
  type: SignUp
  url: https://auth.shapeways.com/register
- group: start
  title: ''
  type: Login
  url: https://auth.shapeways.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shapeways.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shapeways.com/privacy-statement
- group: auth
  href: https://artifacts.apis.io/shapeways/authentication/shapeways-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shapeways-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shapeways/scopes/shapeways-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shapeways-scopes.yml
- group: agent
  href: https://artifacts.apis.io/shapeways/agentic-access/shapeways-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shapeways-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shapeways/security/shapeways-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shapeways-domain-security.yml
- group: build
  href: https://artifacts.apis.io/shapeways/packages/shapeways-packages.yml
  title: ''
  type: Packages
  url: packages/shapeways-packages.yml
- group: build
  href: https://artifacts.apis.io/shapeways/packages/shapeways-packages.yml
  title: ''
  type: SDKs
  url: packages/shapeways-packages.yml
- group: design
  href: https://artifacts.apis.io/shapeways/conventions/shapeways-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shapeways-conventions.yml
- group: design
  href: https://artifacts.apis.io/shapeways/errors/shapeways-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shapeways-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/shapeways/mcp/shapeways-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shapeways-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shapeways/llms/shapeways-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shapeways-llms.txt
- group: design
  href: https://artifacts.apis.io/shapeways/lifecycle/shapeways-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shapeways-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shapeways/conformance/shapeways-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shapeways-conformance.yml
- group: design
  href: https://artifacts.apis.io/shapeways/data-model/shapeways-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shapeways-data-model.yml
- group: agent
  href: https://artifacts.apis.io/shapeways/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.shapeways.com
- group: commercial
  href: https://artifacts.apis.io/shapeways/terms/shapeways-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shapeways-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shapeways/privacy/shapeways-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shapeways-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shapeways/eligibility/shapeways-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shapeways-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shapeways/ai-preferences/shapeways-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shapeways-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shapeways/data-license/shapeways-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shapeways-data-license.yml
created: '2026-07-17'
description: Shapeways is an on-demand 3D printing and additive-manufacturing platform that turns digital 3D models into physical parts across 12 additive technologies and 40+ materials, serving over one million customers in 180+ countries as a turnkey manufacturing partner for prototyping, production, and lifecycle support. Its OAuth 2.0 REST API (base URL https://api.shapeways.com) lets applications browse the material catalog, upload and manage 3D models, retrieve shipping options, and place and track manufacturing orders. Endpoints are versioned with a trailing /v1 path segment; official client libraries are published for PHP, Python, JavaScript, Go, and C++.
image: http://www.shapeways.com/wp-content/uploads/2021/03/SW-Thumbnail-Horizontal-1.jpg
layout: provider
modified: '2026-10-06'
name: Shapeways
nav: Providers
network: true
overview: 'Shapeways publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Cart API, Materials API, Models API, and 1 more. Tagged areas include Company, 3D Printing, Manufacturing, Prototyping, and Hardware.


  The Shapeways catalog on APIs.io includes 1 Spectral governance ruleset.


  Shapeways'' developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, authentication, and 27 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Shapeways API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: shapeways-rules
scopes:
- name: Shapeways Scopes
  scope_count: 0
  slug: shapeways-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 13.8
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shapeways/shapeways-2026-09-02T155109.png
security:
- kind: authentication
  name: Shapeways Authentication
  slug: shapeways-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Shapeways Domain Security
  slug: shapeways-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Manage Shapeways 3D models
  slug: shapeways-manage-models
  url: https://artifacts.apis.io/shapeways/skills/shapeways-manage-models.md
- name: Upload a model and place a Shapeways order
  slug: shapeways-upload-and-order
  url: https://artifacts.apis.io/shapeways/skills/shapeways-upload-and-order.md
slug: shapeways
tags:
- Company
- 3D Printing
- Manufacturing
- Prototyping
- Hardware
- Fulfillment
- E-Commerce
website: https://www.shapeways.com
---
