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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 0
  name: Codev Agentic Access
  operation_count: 75
  slug: codev-agentic-access
  summary_line: 75 operations · 37 acting
api_count: 1
apis:
- description: The auth API from Codev, for auth.
  name: Codev Auth API
  slug: codev-auth-api
- description: The campaigns API from Codev, for campaigns.
  name: Codev Campaigns API
  slug: codev-campaigns-api
- description: The companies API from Codev, for companies.
  name: Codev Companies API
  slug: codev-companies-api
- description: The coverage API from Codev, for coverage.
  name: Codev Coverage API
  slug: codev-coverage-api
- description: The credits API from Codev, for credits.
  name: Codev Credits API
  slug: codev-credits-api
- description: The Email API API from Codev, for email api.
  name: Codev Email API
  slug: codev-email-api-api
- description: The Health API from Codev, for health.
  name: Codev Health API
  slug: codev-health-api
- description: The instantly API from Codev, for instantly.
  name: Codev Instantly API
  slug: codev-instantly-api
- description: The leads API from Codev, for leads.
  name: Codev Leads API
  slug: codev-leads-api
- description: The lookups API from Codev, for lookups.
  name: Codev Lookups API
  slug: codev-lookups-api
- description: The projects API from Codev, for projects.
  name: Codev Projects API
  slug: codev-projects-api
- description: The users API from Codev, for users.
  name: Codev Users API
  slug: codev-users-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/codev/agentic-access/codev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/codev/rules/codev-rules.yml
  title: ''
  type: Spectral
  url: rules/codev-rules.yml
- group: design
  href: https://artifacts.apis.io/codev/json-ld/codev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codev-context.jsonld
- group: design
  href: https://artifacts.apis.io/codev/vocabulary/codev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codev/data-model/codev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codev-data-model.yml
- group: design
  href: https://artifacts.apis.io/codev/errors/codev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codev/conformance/codev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codev/llms/codev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codev-llms.txt
- group: other
  href: https://artifacts.apis.io/codev/a2a/codev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/codev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/codev/well-known/codev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codev-well-known.yml
- group: other
  href: https://artifacts.apis.io/codev/hosts/codev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codev-hosts.yml
- group: other
  href: https://artifacts.apis.io/codev/vendors/codev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codev-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.co.dev/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.co.dev/
- group: auth
  href: https://artifacts.apis.io/codev/authentication/codev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codev/security/codev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://co.dev/?ref=YC
coverage:
  checked: '2026-12-14'
  detail: Docs site returns a JavaScript shell with no machine‑readable spec, and the only OpenAPI found describes an Email API unrelated to Codev.
  evidence:
  - status: 200
    url: https://docs.co.dev/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Codev provides an AI‑agent development platform that lets developers build, deploy, and scale applications quickly. The service offers comprehensive documentation, quick‑start guides, and integrations such as Supabase for authentication and email handling. It targets developers building AI‑driven software, offering best‑practice guidance, prompt‑engineering tips, and community support via Discord. The platform is hosted on Mintlify and emphasizes ease of use and rapid iteration.
jsonld:
- class_count: 120
  name: Codev Context
  property_count: 299
  slug: codev-context
layout: provider
modified: '2026-12-14'
name: Codev
nav: Providers
network: true
overview: 'Codev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Auth API, Campaigns API, Companies API, and 9 more. Tagged areas include Company.


  The Codev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Codev''s developer surface includes getting-started guide, documentation, authentication, and 15 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Codev API Rules
  rule_count: 49
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 14
  slug: codev-rules
scopes:
- name: Codev Scopes
  scope_count: 0
  slug: codev-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 36.8
    catalog_earned_first_party: 0.0
    catalog_gap: 78.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.7
    developer_ergonomics: 34.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Codev Authentication
  slug: codev-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Codev Domain Security
  slug: codev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: codev-auth-login-flow
  slug: codev-auth-login-flow
  url: https://artifacts.apis.io/codev/skills/codev-auth-login-flow.md
- name: codev-create-and-manage-company-search
  slug: codev-create-and-manage-company-search
  url: https://artifacts.apis.io/codev/skills/codev-create-and-manage-company-search.md
- name: codev-create-and-retrieve-project
  slug: codev-create-and-retrieve-project
  url: https://artifacts.apis.io/codev/skills/codev-create-and-retrieve-project.md
- name: codev-create-and-verify-list
  slug: codev-create-and-verify-list
  url: https://artifacts.apis.io/codev/skills/codev-create-and-verify-list.md
- name: codev-instantly-place-order
  slug: codev-instantly-place-order
  url: https://artifacts.apis.io/codev/skills/codev-instantly-place-order.md
slug: codev
tags:
- Company
website: https://co.dev/?ref=YC
---
