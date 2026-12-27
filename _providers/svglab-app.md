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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: SVG Lab Agentic Access
  operation_count: 36
  slug: svglab-app-agentic-access
  summary_line: 36 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://svglab.app/api/v1
  baseurl_source: declared
  description: The Generate API from SVG Lab — 1 operation(s) for generate.
  name: SVG Lab Generate API
  slug: svglab-app-generate-api
- baseURL: https://svglab.app/api/v1
  baseurl_source: declared
  description: The Guides API from SVG Lab — 2 operation(s) for guides.
  name: SVG Lab Guides API
  slug: svglab-app-guides-api
- baseURL: https://svglab.app/api/v1
  baseurl_source: declared
  description: The Jobs API from SVG Lab — 1 operation(s) for jobs.
  name: SVG Lab Jobs API
  slug: svglab-app-jobs-api
- baseURL: https://svglab.app/api/v1
  baseurl_source: declared
  description: The Ops API from SVG Lab — 2 operation(s) for ops.
  name: SVG Lab Ops API
  slug: svglab-app-ops-api
- baseURL: https://svglab.app/api/v1
  baseurl_source: declared
  description: The Projects API from SVG Lab — 24 operation(s) for projects.
  name: SVG Lab Projects API
  slug: svglab-app-projects-api
- baseURL: https://svglab.app/api/v1
  baseurl_source: declared
  description: The Tools API from SVG Lab — 1 operation(s) for tools.
  name: SVG Lab Tools API
  slug: svglab-app-tools-api
- baseURL: https://svglab.app/api/v1
  baseurl_source: declared
  description: The Uploads API from SVG Lab — 2 operation(s) for uploads.
  name: SVG Lab Uploads API
  slug: svglab-app-uploads-api
- baseURL: https://svglab.app/api/v1
  baseurl_source: declared
  description: The Usage API from SVG Lab — 1 operation(s) for usage.
  name: SVG Lab Usage API
  slug: svglab-app-usage-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/svglab-app/capabilities/svglab-app-capability-edges.yml
  title: SVG Lab Business Capability Map
  type: CapabilityMap
  url: capabilities/svglab-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/svglab-app/agentic-access/svglab-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/svglab-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/svglab-app/plans/svglab-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/svglab-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/svglab-app/rules/svglab-app-rules.yml
  title: ''
  type: Spectral
  url: rules/svglab-app-rules.yml
- group: design
  href: https://artifacts.apis.io/svglab-app/json-ld/svglab-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/svglab-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/svglab-app/vocabulary/svglab-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/svglab-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/svglab-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/svglab-app/data-model/svglab-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/svglab-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/svglab-app/conventions/svglab-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/svglab-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/svglab-app/conventions/svglab-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/svglab-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/svglab-app/authentication/svglab-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/svglab-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/svglab-app/errors/svglab-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/svglab-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/svglab-app/conformance/svglab-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/svglab-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/svglab-app/llms/svglab-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/svglab-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/svglab-app/well-known/svglab-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svglab-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/svglab-app/hosts/svglab-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svglab-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/svglab-app/vendors/svglab-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/svglab-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://svglab.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svglab.app/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ottoman9
- group: operate
  title: ''
  type: ChangeLog
  url: https://svglab.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://svglab.app/mcp-setup
- group: auth
  href: https://artifacts.apis.io/svglab-app/security/svglab-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svglab-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svglab.app/
- group: docs
  title: ''
  type: Documentation
  url: https://svglab.app/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://svglab.app/api-docs
- group: operate
  title: ''
  type: Support
  url: https://svglab.app/support
- group: commercial
  title: ''
  type: Pricing
  url: https://svglab.app/billing
- group: company
  title: ''
  type: Blog
  url: https://svglab.app/blog
created: '2026-11-25'
description: SVG Lab is an AI-native design space and a free online SVG editor, developed by Cognis Technologies (SMC-Private) Limited. It offers AI‑assisted creation of app screens, logos, icons, and vector illustrations directly in the browser, with free tier access and export options for SVG, PNG, and PDF. The platform includes an MCP, ChatGPT plugin, Claude connector, and public API for integration.
image: https://svglab.app/og.png?v=2
json_schemas:
- name: JobAccepted
  property_count: 3
  slug: svglab-app-job-accepted
- name: Job
  property_count: 8
  slug: svglab-app-job
- name: OpCall
  property_count: 2
  slug: svglab-app-op-call
- name: Result
  property_count: 3
  slug: svglab-app-result
jsonld:
- class_count: 5
  name: Svglab App Context
  property_count: 18
  slug: svglab-app-context
layout: provider
modified: '2026-11-25'
name: SVG Lab
nav: Providers
network: true
overview: 'SVG Lab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Generate API, Guides API, Jobs API, and 5 more. Tagged areas include Artificial Intelligence, Design, SVG, Editor, and Free.


  The SVG Lab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SVG Lab''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, support, pricing, and 22 more developer resources.'
plans:
- name: SVG Lab Plans Pricing
  plan_count: 7
  slug: svglab-app-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: SVG Lab API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 6
  slug: svglab-app-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.44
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
    contract_quality: 69.1
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SVG Lab Authentication
  slug: svglab-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SVG Lab Domain Security
  slug: svglab-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: svglab-app-create-project-and-place-asset
  slug: svglab-app-create-project-and-place-asset
  url: https://artifacts.apis.io/svglab-app/skills/svglab-app-create-project-and-place-asset.md
slug: svglab-app
tags:
- Artificial Intelligence
- Design
- SVG
- Editor
- Free
website: https://svglab.app/
---
