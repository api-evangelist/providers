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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 6
  name: Fwozen Agentic Access
  operation_count: 88
  slug: fwozen-com-agentic-access
  summary_line: 88 operations · 40 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: 'Minting, rotating and revoking `fwz_` keys. Session credential only, always: a key can never mint another key.'
  name: Fwozen API keys API
  slug: fwozen-com-api-keys-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: The append-only record. Every freeze, thaw, exception and enforcement write, with an actor and a source on every row, plus a CSV export.
  name: Fwozen Audit API
  slug: fwozen-com-audit-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: 'Plans, entitlements, the no-card trial, and links to Stripe. No route here takes a card or completes a payment: they return a URL for a human to open.'
  name: Fwozen Billing API
  slug: fwozen-com-billing-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: Watched branches. Watching a branch is what tells Fwozen where to write the `fwozen` check and whose rules to read, and a branch id (`wbr_…`) is what a branch-scoped freeze names.
  name: Fwozen Branches API
  slug: fwozen-com-branches-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: 'What GitHub actually says about each watched branch: whether the `fwozen` check is active, required and pinned, plus the snippets for making it so. Setup is session-only.'
  name: Fwozen Enforcement API
  slug: fwozen-com-enforcement-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: Letting one pull request through an active freeze, with a reason and a time limit, and the request-and-approve flow for organizations that require a second person.
  name: Fwozen Exceptions API
  slug: fwozen-com-exceptions-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: Starting, listing, extending and lifting freezes, and the freeze-state endpoint a pipeline polls. Lifting is never blocked by a billing state.
  name: Fwozen Freezes API
  slug: fwozen-com-freezes-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: The Fwozen organization, its members, and the onboarding steps that create one. One organization holds many GitHub installations.
  name: Fwozen Organizations API
  slug: fwozen-com-organizations-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: The repositories Fwozen can see, and the ones you have enabled. Private repos are the billable unit, and Fwozen never enables one on its own.
  name: Fwozen Repositories API
  slug: fwozen-com-repositories-api
- baseURL: https://api.fwozen.com
  baseurl_source: declared
  description: Recurring and one-off freeze windows in a real timezone. A window is a wall-clock time plus a calendar day offset, never a duration, which is what makes it survive a DST change.
  name: Fwozen Schedules API
  slug: fwozen-com-schedules-api
artifact_total: 39
common:
- group: other
  href: https://artifacts.apis.io/fwozen-com/capabilities/fwozen-com-capability-edges.yml
  title: Fwozen Business Capability Map
  type: CapabilityMap
  url: capabilities/fwozen-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fwozen-com/agentic-access/fwozen-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fwozen-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fwozen-com/plans/fwozen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fwozen-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fwozen-com/rules/fwozen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fwozen-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fwozen-com/json-ld/fwozen-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fwozen-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fwozen-com/vocabulary/fwozen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fwozen-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fwozen-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fwozen-com/data-model/fwozen-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fwozen-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/fwozen-com/cli/fwozen-com-cli.yml
  title: ''
  type: CLI
  url: cli/fwozen-com-cli.yml
- group: design
  href: https://artifacts.apis.io/fwozen-com/errors/fwozen-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fwozen-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fwozen-com/conformance/fwozen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fwozen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fwozen-com/llms/fwozen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fwozen-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fwozen-com/well-known/fwozen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fwozen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fwozen-com/hosts/fwozen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fwozen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fwozen-com/vendors/fwozen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fwozen-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fwozen.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://fwozen.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fwozen.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://fwozen.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://fwozen.com/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/fwozen-com/authentication/fwozen-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fwozen-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fwozen-com/security/fwozen-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fwozen-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fwozen-com/security/fwozen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fwozen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fwozen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fwozen.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fwozen.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://fwozen.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://fwozen.com/how-it-works
- group: operate
  title: ''
  type: Changelog
  url: https://fwozen.com/changelog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fwozen.com/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://fwozen.com/openapi.json
  - status: null
    url: https://api.fwozen.com/openapi.json
  - status: 401
    url: https://api.fwozen.com/mcp
  - status: 401
    url: https://api.fwozen.com/v1/graphql
  - status: 200
    url: https://fwozen.com/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Fwozen provides organization‑wide code and deploy freeze capabilities for GitHub. It lets teams schedule merge blocks during releases, holidays, or incidents via a web app, Slack, or API. The service is free‑tier available and integrates with GitHub rules to automatically enforce freezes.
image: https://fwozen.com/og/fwozen.png
json_schemas:
- name: ApiKeyPage
  property_count: 2
  slug: fwozen-com-api-key-page
- name: ApiKey
  property_count: 13
  slug: fwozen-com-api-key
- name: ApiKeyScopes
  property_count: 2
  slug: fwozen-com-api-key-scopes
- name: ApiKeyWithSecret
  property_count: 2
  slug: fwozen-com-api-key-with-secret
- name: AuditActions
  property_count: 2
  slug: fwozen-com-audit-actions
- name: AuditEntryPage
  property_count: 2
  slug: fwozen-com-audit-entry-page
- name: Billing
  property_count: 15
  slug: fwozen-com-billing
- name: CreateApiKeyInputInput
  property_count: 5
  slug: fwozen-com-create-api-key-input-input
- name: DisableReposInputInput
  property_count: 4
  slug: fwozen-com-disable-repos-input-input
- name: EnableReposInputInput
  property_count: 6
  slug: fwozen-com-enable-repos-input-input
- name: EnableReposResult
  property_count: 6
  slug: fwozen-com-enable-repos-result
- name: EnforcementDetailView
  property_count: 24
  slug: fwozen-com-enforcement-detail-view
- name: EnforcementSummary
  property_count: 7
  slug: fwozen-com-enforcement-summary
- name: ExceptionRequest
  property_count: 26
  slug: fwozen-com-exception-request
- name: Freeze
  property_count: 29
  slug: fwozen-com-freeze
- name: PreviewGlobInputInput
  property_count: 3
  slug: fwozen-com-preview-glob-input-input
- name: PreviewGlobResult
  property_count: 3
  slug: fwozen-com-preview-glob-result
- name: Repo
  property_count: 17
  slug: fwozen-com-repo
- name: RotateApiKeyInputInput
  property_count: 2
  slug: fwozen-com-rotate-api-key-input-input
- name: Schedule
  property_count: 30
  slug: fwozen-com-schedule
jsonld:
- class_count: 120
  name: Fwozen Com Context
  property_count: 357
  slug: fwozen-com-context
layout: provider
modified: '2026-11-09'
name: Fwozen
nav: Providers
network: true
overview: 'Fwozen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API keys API, Audit API, Billing API, and 7 more. Tagged areas include GitHub, code freeze, merge freeze, deploy gate, and Security.


  The Fwozen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fwozen''s developer surface includes CLI, support, engineering blog, API reference, authentication, documentation, pricing, and 23 more developer resources.'
plans:
- name: Fwozen Plans Pricing
  plan_count: 3
  slug: fwozen-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Fwozen API Rules
  rule_count: 70
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 10
  slug: fwozen-com-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.93
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fwozen-com/fwozen-com-2026-12-08T211149.png
security:
- kind: authentication
  name: Fwozen Authentication
  slug: fwozen-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fwozen Domain Security
  slug: fwozen-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Fwozen Vulnerability Disclosure
  slug: fwozen-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: fwozen-com-bootstrap-organization
  slug: fwozen-com-bootstrap-organization
  url: https://artifacts.apis.io/fwozen-com/skills/fwozen-com-bootstrap-organization.md
- name: fwozen-com-watch-branch
  slug: fwozen-com-watch-branch
  url: https://artifacts.apis.io/fwozen-com/skills/fwozen-com-watch-branch.md
slug: fwozen-com
tags:
- GitHub
- code freeze
- merge freeze
- deploy gate
- Security
website: https://fwozen.com/
---
