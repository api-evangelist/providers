---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-20'
api_count: 2
apis:
- description: Public REST API for Autotouch AI enabling lead retrieval, creation, and management as documented in the API reference.
  name: Autotouch API
  slug: autotouch-api-2
- baseURL: https://app.autotouch.ai
  baseurl_source: declared
  description: Autotouch AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Autotouch AI API
  slug: autotouch-api
artifact_total: 13
asyncapis:
- description: ''
  name: Autotouch Webhooks
  slug: autotouch-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/autotouch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.autotouch.ai/security
- group: build
  href: https://artifacts.apis.io/autotouch/packages/autotouch-packages.yml
  title: ''
  type: SDKs
  url: packages/autotouch-packages.yml
- group: build
  href: https://artifacts.apis.io/autotouch/packages/autotouch-packages.yml
  title: ''
  type: Packages
  url: packages/autotouch-packages.yml
- group: auth
  href: https://artifacts.apis.io/autotouch/security/autotouch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autotouch-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/autotouch/plans/autotouch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autotouch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autotouch/rules/autotouch-rules.yml
  title: ''
  type: Spectral
  url: rules/autotouch-rules.yml
- group: design
  href: https://artifacts.apis.io/autotouch/json-ld/autotouch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autotouch-context.jsonld
- group: design
  href: https://artifacts.apis.io/autotouch/vocabulary/autotouch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autotouch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/autotouch/asyncapi/autotouch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autotouch-webhooks.yml
- group: design
  href: https://artifacts.apis.io/autotouch/data-model/autotouch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autotouch-data-model.yml
- group: build
  href: https://artifacts.apis.io/autotouch/cli/autotouch-cli.yml
  title: ''
  type: CLI
  url: cli/autotouch-cli.yml
- group: auth
  href: https://artifacts.apis.io/autotouch/authentication/autotouch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autotouch-authentication.yml
- group: design
  href: https://artifacts.apis.io/autotouch/conformance/autotouch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autotouch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autotouch/llms/autotouch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autotouch-llms.txt
- group: agent
  href: https://artifacts.apis.io/autotouch/well-known/autotouch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autotouch-well-known.yml
- group: other
  href: https://artifacts.apis.io/autotouch/hosts/autotouch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autotouch-hosts.yml
- group: other
  href: https://artifacts.apis.io/autotouch/vendors/autotouch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autotouch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autotouch.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.autotouch.ai/security
- group: company
  title: ''
  type: Blog
  url: https://www.autotouch.ai/blog
- group: auth
  href: https://artifacts.apis.io/autotouch/security/autotouch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autotouch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autotouch.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.autotouch.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.autotouch.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.autotouch.ai/docs/api/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.autotouch.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autotouch.ai/privacy-policy
coverage:
  checked: '2026-12-15'
  detail: Developer documentation is available but no machine-readable contract could be fetched.
  evidence:
  - status: 200
    url: https://www.autotouch.ai/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Autotouch AI is the AI‑first sales engagement platform for growing sales teams. Its AI agents research accounts, find verified emails and mobiles, build sequences and queue parallel‑dialer calls, all with rep approval. The platform offers multichannel outreach, unified inbox, signal enrichment, CRM sync, and a public REST API, CLI, MCP server and webhooks. Pricing starts at $299/month for a starter plan.
image: https://www.autotouch.ai/og-image-v2.png
json_schemas:
- name: PostApiBlacklistRequest
  property_count: 3
  slug: autotouch-post-api-blacklist-request
- name: PostApiTablesRequest
  property_count: 1
  slug: autotouch-post-api-tables-request
- name: PostApiTablesTableIdColumnsColumnIdRunRequest
  property_count: 4
  slug: autotouch-post-api-tables-table-id-columns-column-id-run-request
jsonld:
- class_count: 3
  name: Autotouch Context
  property_count: 8
  slug: autotouch-context
layout: provider
modified: '2026-12-05'
name: Autotouch AI
nav: Providers
network: true
overview: 'Autotouch AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales Engagement, Automation, Outbound, and B2B.


  The Autotouch AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Autotouch AI''s developer surface includes CLI, authentication, engineering blog, documentation, API reference, getting-started guide, pricing, and 21 more developer resources.'
plans:
- name: Autotouch AI Plans Pricing
  plan_count: 3
  slug: autotouch-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Autotouch AI API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 3
  slug: autotouch-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 44.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.86
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.3
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 31.6
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autotouch/autotouch-2026-12-08T193424.png
security:
- kind: authentication
  name: Autotouch AI Authentication
  slug: autotouch-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Autotouch AI Domain Security
  slug: autotouch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Autotouch AI Trust Center
  slug: autotouch-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: autotouch-propose-and-activate-play
  slug: autotouch-propose-and-activate-play
slug: autotouch
tags:
- Artificial Intelligence
- Sales Engagement
- Automation
- Outbound
- B2B
website: https://www.autotouch.ai
---
