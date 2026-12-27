---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Prosp Agentic Access
  operation_count: 34
  slug: prosp-cc-agentic-access
  summary_line: 34 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: Check your current credit balance and the per-discovery cost.
  name: Prosp Credits API
  slug: prosp-cc-credits-api
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: Start and track discoveries — the recommended REST surface (`/api/v1/discoveries`).
  name: Prosp Discoveries API
  slug: prosp-cc-discoveries-api
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: Alternative `/mcp/*` job endpoints — equivalent to the `discoveries` surface.
  name: Prosp Discovery API
  slug: prosp-cc-discovery-api
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: Saved Ideal-Customer-Profile criteria templates you can re-run by id.
  name: Prosp Icps API
  slug: prosp-cc-icps-api
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: 'Grounded outreach-message generation (`/api/v1/message-intelligence`): register a generation, poll its status until it is terminal, cancel it while it is still queued or composing.'
  name: Prosp Message Intelligence API
  slug: prosp-cc-message-intelligence-api
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: The opportunities API from Prosp — 1 operation(s) for opportunities.
  name: Prosp Opportunities API
  slug: prosp-cc-opportunities-api
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: Read, search, and acknowledge the companies your discoveries found.
  name: Prosp Prospects API
  slug: prosp-cc-prospects-api
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: Service health.
  name: Prosp System API
  slug: prosp-cc-system-api
- baseURL: https://api.prosp.cc
  baseurl_source: declared
  description: Self-serve onboarding for your CRM connection (`/api/v1/tenant/odoo-connection`).
  name: Prosp Tenant API
  slug: prosp-cc-tenant-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/prosp-cc/agentic-access/prosp-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prosp-cc-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/prosp-cc/plans/prosp-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prosp-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prosp-cc/rules/prosp-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/prosp-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/prosp-cc/json-ld/prosp-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prosp-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/prosp-cc/vocabulary/prosp-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prosp-cc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prosp-cc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prosp-cc/data-model/prosp-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prosp-cc-data-model.yml
- group: design
  href: https://artifacts.apis.io/prosp-cc/conventions/prosp-cc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prosp-cc-conventions.yml
- group: design
  href: https://artifacts.apis.io/prosp-cc/conventions/prosp-cc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prosp-cc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/prosp-cc/authentication/prosp-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prosp-cc-authentication.yml
- group: design
  href: https://artifacts.apis.io/prosp-cc/errors/prosp-cc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prosp-cc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prosp-cc/conformance/prosp-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prosp-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prosp-cc/llms/prosp-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prosp-cc-llms.txt
- group: agent
  href: https://artifacts.apis.io/prosp-cc/well-known/prosp-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prosp-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/prosp-cc/hosts/prosp-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prosp-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/prosp-cc/vendors/prosp-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prosp-cc-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://prosp.cc/agent-setup.txt
- group: auth
  href: https://artifacts.apis.io/prosp-cc/scopes/prosp-cc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/prosp-cc-scopes.yml
- group: auth
  href: https://artifacts.apis.io/prosp-cc/security/prosp-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosp-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prosp.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://prosp.cc/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://prosp.cc/docs/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://prosp.cc/docs/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://prosp.cc/go/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prosp.cc/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://prosp.cc/contact/
created: '2026-11-22'
description: Prosp provides a service that helps users find companies that match specific criteria by searching the web and comparing each company’s own website with the request. Users can describe the target companies in a single sentence, and Prosp returns matches, facilitating outreach and market research. The platform is accessible via a Telegram bot and integrates with ChatGPT and Claude, offering multilingual support and pricing plans for varying search volumes.
json_schemas:
- name: CreditLedger
  property_count: 10
  slug: prosp-cc-credit-ledger
- name: JobAccepted
  property_count: 10
  slug: prosp-cc-job-accepted
- name: JobResult
  property_count: 18
  slug: prosp-cc-job-result
- name: JobStatus
  property_count: 25
  slug: prosp-cc-job-status
- name: MessageGenerationRequest
  property_count: 6
  slug: prosp-cc-message-generation-request
- name: TenantOdooConnectionRequest
  property_count: 9
  slug: prosp-cc-tenant-odoo-connection-request
jsonld:
- class_count: 48
  name: Prosp Cc Context
  property_count: 272
  slug: prosp-cc-context
layout: provider
modified: '2026-11-22'
name: Prosp
nav: Providers
network: true
overview: 'Prosp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Credits API, Discoveries API, Discovery API, and 6 more. Tagged areas include Company, B2B, Sales, Outreach, and Market Research.


  The Prosp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prosp''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Prosp Plans Pricing
  plan_count: 3
  slug: prosp-cc-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Prosp API Rules
  rule_count: 73
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 13
  slug: prosp-cc-rules
scopes:
- name: Prosp Scopes
  scope_count: 1
  slug: prosp-cc-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.54
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 41.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.9
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Prosp Authentication
  slug: prosp-cc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Prosp Domain Security
  slug: prosp-cc-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: prosp-cc-create-and-get-icp
  slug: prosp-cc-create-and-get-icp
  url: https://artifacts.apis.io/prosp-cc/skills/prosp-cc-create-and-get-icp.md
- name: prosp-cc-discover-run
  slug: prosp-cc-discover-run
  url: https://artifacts.apis.io/prosp-cc/skills/prosp-cc-discover-run.md
- name: prosp-cc-get-prospects
  slug: prosp-cc-get-prospects
  url: https://artifacts.apis.io/prosp-cc/skills/prosp-cc-get-prospects.md
- name: prosp-cc-odoo-connection-management
  slug: prosp-cc-odoo-connection-management
  url: https://artifacts.apis.io/prosp-cc/skills/prosp-cc-odoo-connection-management.md
- name: prosp-cc-run-discovery
  slug: prosp-cc-run-discovery
  url: https://artifacts.apis.io/prosp-cc/skills/prosp-cc-run-discovery.md
slug: prosp-cc
tags:
- Company
- B2B
- Sales
- Outreach
- Market Research
website: https://prosp.cc/
---
