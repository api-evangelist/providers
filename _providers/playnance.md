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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 382
  human_in_the_loop: 9
  name: Playnance Agentic Access
  operation_count: 636
  slug: playnance-agentic-access
  summary_line: 636 operations · 382 acting · 9 human-in-the-loop
api_count: 1
apis:
- description: Playnance provides a gaming brand launch platform with API documentation at /docs. No machine‑readable OpenAPI spec was found.
  name: Playnance API
  slug: playnance-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Agents API from Playnance, for agents.
  name: Playnance Agents API
  slug: playnance-agents-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Ai API from Playnance, for ai.
  name: Playnance AI API
  slug: playnance-ai-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The App Catalog Items API from Playnance, for app catalog items.
  name: Playnance App Catalog Items API
  slug: playnance-app-catalog-items-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The App Folders API from Playnance, for app folders.
  name: Playnance App Folders API
  slug: playnance-app-folders-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Apps API from Playnance, for apps.
  name: Playnance Apps API
  slug: playnance-apps-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Apps Trash API from Playnance, for apps trash.
  name: Playnance Apps Trash API
  slug: playnance-apps-trash-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Billing API from Playnance, for billing.
  name: Playnance Billing API
  slug: playnance-billing-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The External Auth API from Playnance, for external auth.
  name: Playnance External Auth API
  slug: playnance-external-auth-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Files API from Playnance, for files.
  name: Playnance Files API
  slug: playnance-files-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Fonts API from Playnance, for fonts.
  name: Playnance Fonts API
  slug: playnance-fonts-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Payment Webhooks API from Playnance, for payment webhooks.
  name: Playnance Payment Webhooks API
  slug: playnance-payment-webhooks-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Payments API from Playnance, for payments.
  name: Playnance Payments API
  slug: playnance-payments-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Session Recordings API from Playnance, for session recordings.
  name: Playnance Session Recordings API
  slug: playnance-session-recordings-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Socket Sessions API from Playnance, for socket sessions.
  name: Playnance Socket Sessions API
  slug: playnance-socket-sessions-api
- baseURL: https://app.base44.com
  baseurl_source: declared
  description: The Workspace API from Playnance, for workspace.
  name: Playnance Workspace API
  slug: playnance-workspace-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/playnance/agentic-access/playnance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/playnance-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/playnance/rules/playnance-rules.yml
  title: ''
  type: Spectral
  url: rules/playnance-rules.yml
- group: design
  href: https://artifacts.apis.io/playnance/json-ld/playnance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/playnance-context.jsonld
- group: design
  href: https://artifacts.apis.io/playnance/vocabulary/playnance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/playnance-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/playnance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/playnance/data-model/playnance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/playnance-data-model.yml
- group: design
  href: https://artifacts.apis.io/playnance/conventions/playnance-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/playnance-conventions.yml
- group: design
  href: https://artifacts.apis.io/playnance/conventions/playnance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/playnance-conventions.yml
- group: design
  href: https://artifacts.apis.io/playnance/errors/playnance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/playnance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/playnance/conformance/playnance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/playnance-conformance.yml
- group: other
  href: https://artifacts.apis.io/playnance/hosts/playnance-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/playnance-hosts.yml
- group: other
  href: https://artifacts.apis.io/playnance/vendors/playnance-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/playnance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/playnance/security/playnance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playnance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/playnance/authentication/playnance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/playnance-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/playnance
coverage:
  checked: '2026-12-19'
  detail: Docs at https://playnance.ai/docs are HTML pages with no OpenAPI/Swagger/GraphQL spec discovered.
  evidence:
  - status: 200
    url: https://playnance.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: 'Playnance is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
jsonld:
- class_count: 120
  name: Playnance Context
  property_count: 391
  slug: playnance-context
layout: provider
modified: '2026-12-19'
name: Playnance
nav: Providers
network: true
overview: 'Playnance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Agents API, AI API, App Catalog Items API, and 13 more. Tagged areas include Company.


  The Playnance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Playnance''s developer surface includes authentication and 14 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Playnance API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 16
  slug: playnance-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 27.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 36.8
    catalog_earned_first_party: 0.0
    catalog_gap: 78.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 17.9
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Playnance Authentication
  slug: playnance-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Playnance Domain Security
  slug: playnance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playnance
tags:
- Company
website: https://equityzen.com/company/playnance
---
