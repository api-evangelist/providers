---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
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
  score: 33.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Verification API for FetchSandbox, providing endpoints to run verification pilots and retrieve results.
  name: FetchSandbox API
  slug: fetchsandbox-api
- description: 'FetchSandbox API as documented publicly: 98 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FetchSandbox API
  slug: fetchsandbox-com-api
artifact_total: 8
asyncapis:
- description: ''
  name: Fetchsandbox Com Webhooks
  slug: fetchsandbox-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/fetchsandbox-com/plans/fetchsandbox-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fetchsandbox-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fetchsandbox-com/rules/fetchsandbox-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fetchsandbox-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fetchsandbox-com/json-ld/fetchsandbox-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fetchsandbox-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fetchsandbox-com/vocabulary/fetchsandbox-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fetchsandbox-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fetchsandbox-com/asyncapi/fetchsandbox-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fetchsandbox-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fetchsandbox-com/data-model/fetchsandbox-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fetchsandbox-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/fetchsandbox-com/sandbox/fetchsandbox-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fetchsandbox-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fetchsandbox-com/conformance/fetchsandbox-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetchsandbox-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fetchsandbox-com/llms/fetchsandbox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fetchsandbox-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fetchsandbox-com/hosts/fetchsandbox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fetchsandbox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fetchsandbox-com/vendors/fetchsandbox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fetchsandbox-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fetchsandbox-com/packages/fetchsandbox-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fetchsandbox-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fetchsandbox-com/packages/fetchsandbox-com-packages.yml
  title: ''
  type: Packages
  url: packages/fetchsandbox-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fetchsandbox.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fetchsandbox.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fetchsandbox.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fetchsandbox
- group: company
  title: ''
  type: Blog
  url: https://fetchsandbox.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://fetchsandbox.com/faq
- group: auth
  href: https://artifacts.apis.io/fetchsandbox-com/security/fetchsandbox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetchsandbox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fetchsandbox.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fetchsandbox.com/docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fetchsandbox/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fetchsandbox/brownfield-agentmail-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fetchsandbox/playground
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fetchsandbox/brownfield-stripe-demo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fetchsandbox/brownfield-surge-demo
coverage:
  checked: '2026-11-07'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://fetchsandbox.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FetchSandbox provides a verification factory for software changes, piloting a sandbox where teams can define deterministic verification rules, run failure injection, and get evidence receipts. It offers free integration engine and scoped team pilots to ensure code behaves as expected before shipping, supporting AI code verification, invariant testing, and workflow verification.
image: https://fetchsandbox.com/opengraph-image?9a6529620fdafb31
json_schemas:
- name: PostApiSandboxesRequest
  property_count: 1
  slug: fetchsandbox-com-post-api-sandboxes-request
jsonld:
- class_count: 1
  name: Fetchsandbox Com Context
  property_count: 1
  slug: fetchsandbox-com-context
layout: provider
modified: '2026-11-07'
name: FetchSandbox
nav: Providers
network: true
overview: 'FetchSandbox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Verification, Sandbox, Artificial Intelligence, and Testing.


  The FetchSandbox catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FetchSandbox''s developer surface includes sandbox, pricing, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: FetchSandbox Plans Pricing
  plan_count: 4
  slug: fetchsandbox-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: FetchSandbox API Rules
  rule_count: 32
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 2
  slug: fetchsandbox-com-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 36.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.5
    developer_ergonomics: 43.5
    discoverability: 64.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FetchSandbox Domain Security
  slug: fetchsandbox-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fetchsandbox-com
tags:
- Company
- Verification
- Sandbox
- Artificial Intelligence
- Testing
website: https://fetchsandbox.com/
---
