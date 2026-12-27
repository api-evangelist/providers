---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Pressa Agentic Access
  operation_count: 14
  slug: pressa-dev-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.pressa.dev
  baseurl_source: declared
  description: Usage and plan limits.
  name: Pressa Account API
  slug: pressa-dev-account-api
- baseURL: https://api.pressa.dev
  baseurl_source: declared
  description: The Compile API from Pressa — 2 operation(s) for compile.
  name: Pressa Compile API
  slug: pressa-dev-compile-api
- baseURL: https://api.pressa.dev
  baseurl_source: declared
  description: Model Context Protocol endpoint (Streamable HTTP). JSON-RPC 2.0, stateless, no key required.
  name: Pressa MCP API
  slug: pressa-dev-mcp-api
- baseURL: https://api.pressa.dev
  baseurl_source: declared
  description: The public template gallery at pressa.dev/templates.
  name: Pressa public templates API
  slug: pressa-dev-public-templates-api
- baseURL: https://api.pressa.dev
  baseurl_source: declared
  description: Render a stored template with JSON data.
  name: Pressa Render API
  slug: pressa-dev-render-api
- baseURL: https://api.pressa.dev
  baseurl_source: declared
  description: Stored LaTeX templates.
  name: Pressa Templates API
  slug: pressa-dev-templates-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/pressa-dev/capabilities/pressa-dev-capability-edges.yml
  title: Pressa Business Capability Map
  type: CapabilityMap
  url: capabilities/pressa-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pressa-dev/agentic-access/pressa-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pressa-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pressa-dev/plans/pressa-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pressa-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pressa-dev/rules/pressa-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pressa-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pressa-dev/json-ld/pressa-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pressa-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pressa-dev/vocabulary/pressa-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pressa-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pressa-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pressa-dev/data-model/pressa-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pressa-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/pressa-dev/cli/pressa-dev-cli.yml
  title: ''
  type: CLI
  url: cli/pressa-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/pressa-dev/authentication/pressa-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pressa-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/pressa-dev/errors/pressa-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pressa-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pressa-dev/conformance/pressa-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pressa-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pressa-dev/llms/pressa-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pressa-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/pressa-dev/well-known/pressa-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pressa-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/pressa-dev/hosts/pressa-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pressa-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pressa-dev/vendors/pressa-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pressa-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pressa.dev/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pressa-dev
- group: auth
  href: https://artifacts.apis.io/pressa-dev/security/pressa-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pressa-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pressa-dev/security/pressa-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pressa-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pressa.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pressa.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pressa.dev/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://pressa.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pressa.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pressa.dev/terms
- group: company
  title: ''
  type: Blog
  url: https://pressa.dev/blog
created: '2026-11-21'
description: Pressa provides AI‑powered document generation, letting users compile LaTeX to PDF via a simple API without installing TeX Live. The service offers free tier access, multiple AI integrations, and features like templates, examples, and pricing plans. It aims to simplify document creation for developers and businesses.
image: https://pressa.dev/images/og/default.png
json_schemas:
- name: CompileRequest
  property_count: 4
  slug: pressa-dev-compile-request
- name: CompileSuccess
  property_count: 22
  slug: pressa-dev-compile-success
jsonld:
- class_count: 7
  name: Pressa Dev Context
  property_count: 53
  slug: pressa-dev-context
layout: provider
modified: '2026-11-21'
name: Pressa
nav: Providers
network: true
overview: 'Pressa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Compile API, MCP API, and 3 more. Tagged areas include Artificial Intelligence, Document Generation, LaTeX, PDF, and Software-as-a-Service.


  The Pressa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pressa''s developer surface includes CLI, authentication, documentation, API reference, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: Pressa Plans Pricing
  plan_count: 4
  slug: pressa-dev-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Pressa API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: pressa-dev-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.72
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Pressa Authentication
  slug: pressa-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pressa Domain Security
  slug: pressa-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pressa Vulnerability Disclosure
  slug: pressa-dev-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 2
skills:
- name: pressa-dev-manage-templates
  slug: pressa-dev-manage-templates
  url: https://artifacts.apis.io/pressa-dev/skills/pressa-dev-manage-templates.md
- name: pressa-dev-render-public-template
  slug: pressa-dev-render-public-template
  url: https://artifacts.apis.io/pressa-dev/skills/pressa-dev-render-public-template.md
slug: pressa-dev
tags:
- Artificial Intelligence
- Document Generation
- LaTeX
- PDF
- Software-as-a-Service
- Company
website: https://pressa.dev/
---
