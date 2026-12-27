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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Cherished Book Agentic Access
  operation_count: 35
  slug: cherishedbook-com-agentic-access
  summary_line: 35 operations · 17 acting
api_count: 2
apis:
- baseURL: https://app.cherishedbook.com/api/v1
  baseurl_source: declared
  description: The Auth API from Cherished Book — 2 operation(s) for auth.
  name: Cherished Book Auth API
  slug: cherishedbook-com-auth-api
- baseURL: https://app.cherishedbook.com/api/v1
  baseurl_source: declared
  description: The Contributions API from Cherished Book — 6 operation(s) for contributions.
  name: Cherished Book Contributions API
  slug: cherishedbook-com-contributions-api
- baseURL: https://app.cherishedbook.com/api/v1
  baseurl_source: declared
  description: The Me API from Cherished Book — 5 operation(s) for me.
  name: Cherished Book Me API
  slug: cherishedbook-com-me-api
- baseURL: https://app.cherishedbook.com/api/v1
  baseurl_source: declared
  description: The Memorials API from Cherished Book — 12 operation(s) for memorials.
  name: Cherished Book Memorials API
  slug: cherishedbook-com-memorials-api
- baseURL: https://app.cherishedbook.com/api/v1
  baseurl_source: declared
  description: The Organization API from Cherished Book — 1 operation(s) for organization.
  name: Cherished Book Organization API
  slug: cherishedbook-com-organization-api
- baseURL: https://app.cherishedbook.com/api/v1
  baseurl_source: declared
  description: The Owners API from Cherished Book — 1 operation(s) for owners.
  name: Cherished Book Owners API
  slug: cherishedbook-com-owners-api
- baseURL: https://app.cherishedbook.com/api/v1
  baseurl_source: declared
  description: The Ping API from Cherished Book — 1 operation(s) for ping.
  name: Cherished Book Ping API
  slug: cherishedbook-com-ping-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/cherishedbook-com/agentic-access/cherishedbook-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cherishedbook-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cherishedbook-com/rate-limits/cherishedbook-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cherishedbook-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cherishedbook-com/plans/cherishedbook-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cherishedbook-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cherishedbook-com/rules/cherishedbook-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cherishedbook-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cherishedbook-com/json-ld/cherishedbook-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cherishedbook-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cherishedbook-com/vocabulary/cherishedbook-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cherishedbook-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cherishedbook-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cherishedbook-com/data-model/cherishedbook-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cherishedbook-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cherishedbook-com/conventions/cherishedbook-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cherishedbook-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cherishedbook-com/lifecycle/cherishedbook-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cherishedbook-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cherishedbook-com/lifecycle/cherishedbook-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cherishedbook-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cherishedbook-com/errors/cherishedbook-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cherishedbook-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cherishedbook-com/conformance/cherishedbook-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cherishedbook-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cherishedbook-com/overlays/cherishedbook-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cherishedbook-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cherishedbook-com/llms/cherishedbook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cherishedbook-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cherishedbook-com/mcp/cherishedbook-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cherishedbook-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cherishedbook-com/mcp/cherishedbook-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cherishedbook-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cherishedbook-com/well-known/cherishedbook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cherishedbook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cherishedbook-com/hosts/cherishedbook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cherishedbook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cherishedbook-com/vendors/cherishedbook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cherishedbook-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cherishedbook-com/authentication/cherishedbook-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cherishedbook-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cherishedbook-com/security/cherishedbook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cherishedbook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cherishedbook.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cherishedbook.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.cherishedbook.com/developers/ai.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cherishedbook.com/developers/ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cherishedbook.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.cherishedbook.com/onboarding/start
- group: start
  title: ''
  type: Login
  url: https://app.cherishedbook.com
- group: operate
  title: ''
  type: Support
  url: https://support.cherishedbook.com/login
- group: operate
  title: ''
  type: Contact
  url: https://www.cherishedbook.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cherishedbook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cherishedbook.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.cherishedbook.com/about
- group: commercial
  href: https://artifacts.apis.io/cherishedbook-com/terms/cherishedbook-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cherishedbook-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cherishedbook-com/privacy/cherishedbook-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cherishedbook-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cherishedbook-com/eligibility/cherishedbook-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cherishedbook-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cherishedbook-com/ai-preferences/cherishedbook-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cherishedbook-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cherishedbook-com/data-license/cherishedbook-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cherishedbook-com-data-license.yml
created: '2026-11-03'
description: 'Cherished Book (cherishedbook.com) is a collaborative online memorial platform: families create a free memorial ''book'' that everyone who loved the person can write in, adding stories, photographs and messages, with help starting the life story, pet memorials and gifted memorials. For funeral homes and memorial-service providers it offers a JSON HTTP Developer API at https://app.cherishedbook.com/api/v1 (bearer tokens scoped to one organisation), a published OpenAPI 3.1 description, onboarding links, and an MCP server so AI assistants can manage memorials.'
image: https://www.cherishedbook.com/images/og/home-2026-10.jpg
json_schemas:
- name: BroadcastState
  property_count: 11
  slug: cherishedbook-com-broadcast-state
- name: Contribution
  property_count: 14
  slug: cherishedbook-com-contribution
- name: ExportState
  property_count: 8
  slug: cherishedbook-com-export-state
- name: Memorial
  property_count: 15
  slug: cherishedbook-com-memorial
- name: PersonalMemorial
  property_count: 23
  slug: cherishedbook-com-personal-memorial
- name: ProvisionResult
  property_count: 8
  slug: cherishedbook-com-provision-result
jsonld:
- class_count: 10
  name: Cherishedbook Com Context
  property_count: 58
  slug: cherishedbook-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.cherishedbook.com requiring OAuth; 10 tools listed.
  name: Cherished Book MCP server
  slug: cherished-book-mcp-server
modified: '2026-11-03'
name: Cherished Book
nav: Providers
network: true
overview: 'Cherished Book publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Contributions API, Me API, and 4 more. Tagged areas include Company, Memorials, Online Memorials, Funeral Services, and Grief Support.


  The Cherished Book catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cherished Book''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, and 33 more developer resources.'
plans:
- name: Cherished Book Plans Pricing
  plan_count: 3
  slug: cherishedbook-com-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Cherished Book Rate Limits
  slug: cherishedbook-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Cherished Book API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 4
  slug: cherishedbook-com-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.57
  coverage:
    artifact_dirs: 33
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cherishedbook-com/cherishedbook-com-2026-12-08T195915.png
security:
- kind: authentication
  name: Cherished Book Authentication
  slug: cherishedbook-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cherished Book Domain Security
  slug: cherishedbook-com-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: create-a-memorial
  slug: cherishedbook-com-create-a-memorial
  url: https://artifacts.apis.io/cherishedbook-com/skills/cherishedbook-com-create-a-memorial.md
- name: make-a-keepsake
  slug: cherishedbook-com-make-a-keepsake
  url: https://artifacts.apis.io/cherishedbook-com/skills/cherishedbook-com-make-a-keepsake.md
- name: moderate-tributes
  slug: cherishedbook-com-moderate-tributes
  url: https://artifacts.apis.io/cherishedbook-com/skills/cherishedbook-com-moderate-tributes.md
- name: provision-a-memorial-for-a-family
  slug: cherishedbook-com-provision-a-memorial-for-a-family
  url: https://artifacts.apis.io/cherishedbook-com/skills/cherishedbook-com-provision-a-memorial-for-a-family.md
- name: share-and-follow-up
  slug: cherishedbook-com-share-and-follow-up
  url: https://artifacts.apis.io/cherishedbook-com/skills/cherishedbook-com-share-and-follow-up.md
slug: cherishedbook-com
tags:
- Company
- Memorials
- Online Memorials
- Funeral Services
- Grief Support
- Consumer
- MCP
- AI Agents
website: https://www.cherishedbook.com/
---
