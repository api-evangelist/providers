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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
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
  score: 29.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Teamhood REST API for managing organizations, tasks, and resources. Documentation at help.teamhood.com/how-it-works/api/.
  name: Teamhood API
  slug: teamhood-api
- baseURL: https://api.teamhood.com
  baseurl_source: declared
  description: 'Teamhood API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Teamhood API
  slug: teamhood-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/teamhood-com/rules/teamhood-com-rules.yml
  title: ''
  type: Spectral
  url: rules/teamhood-com-rules.yml
- group: design
  href: https://artifacts.apis.io/teamhood-com/json-ld/teamhood-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teamhood-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/teamhood-com/vocabulary/teamhood-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teamhood-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/teamhood-com/data-model/teamhood-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teamhood-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/teamhood-com/authentication/teamhood-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teamhood-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/teamhood-com/conformance/teamhood-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teamhood-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teamhood-com/llms/teamhood-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamhood-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/teamhood-com/well-known/teamhood-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teamhood-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/teamhood-com/hosts/teamhood-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teamhood-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://help.teamhood.com/integrations/webhooks/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.teamhood.com/get-started/first-view/
- group: docs
  title: ''
  type: Documentation
  url: https://help.teamhood.com/
- group: auth
  href: https://artifacts.apis.io/teamhood-com/security/teamhood-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamhood-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamhood.com/
coverage:
  checked: '2026-11-25'
  detail: The provider's API documentation is HTML pages without a published OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://help.teamhood.com/how-it-works/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Teamhood provides project and resource planning software tailored for engineering, architecture, and technical firms. Their platform offers Kanban boards, Gantt charts, time tracking, budgeting, portfolio management, and AI assistants, all accessible via a REST API and webhooks. The service includes enterprise features such as SSO, SCIM, and on‑premise hosting, with data export capabilities and a single inclusive pricing plan.
image: https://teamhood.com/wp-content/uploads/2026/10/teamhood-share-2026-10-1024x535.png
json_schemas:
- name: PatchPublicV1AcmeItemsIdRequest
  property_count: 1
  slug: teamhood-com-patch-public-v1-acme-items-id-request
jsonld:
- class_count: 1
  name: Teamhood Com Context
  property_count: 1
  slug: teamhood-com-context
layout: provider
modified: '2026-11-25'
name: Teamhood
nav: Providers
network: true
overview: 'Teamhood is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, Engineering, Architecture, and Resource Planning.


  The Teamhood catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Teamhood''s developer surface includes authentication, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Teamhood API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: teamhood-com-rules
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 19.2
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Teamhood Authentication
  slug: teamhood-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Teamhood Domain Security
  slug: teamhood-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teamhood-com
tags:
- Project Management
- Engineering
- Architecture
- Resource Planning
website: https://teamhood.com/
---
