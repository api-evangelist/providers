---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://get.flox.dev
  baseurl_source: declared
  description: Flox API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: Flox API
  slug: flox-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/flox/plans/flox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flox-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flox/rules/flox-rules.yml
  title: ''
  type: Spectral
  url: rules/flox-rules.yml
- group: design
  href: https://artifacts.apis.io/flox/json-ld/flox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flox-context.jsonld
- group: design
  href: https://artifacts.apis.io/flox/vocabulary/flox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flox-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flox/data-model/flox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flox-data-model.yml
- group: operate
  href: https://artifacts.apis.io/flox/changelog/flox-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flox-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flox.dev/compliance/
- group: design
  href: https://artifacts.apis.io/flox/conformance/flox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flox/llms/flox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flox-llms.txt
- group: other
  href: https://artifacts.apis.io/flox/a2a/flox-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flox-a2a.yml
- group: auth
  href: https://artifacts.apis.io/flox/well-known/flox-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flox-help-security.txt
- group: agent
  href: https://artifacts.apis.io/flox/well-known/flox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flox-well-known.yml
- group: other
  href: https://artifacts.apis.io/flox/hosts/flox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flox-hosts.yml
- group: other
  href: https://artifacts.apis.io/flox/vendors/flox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flox.dev/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.flox.dev/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flox.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flox.dev/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://flox.dev/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://flox.dev/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jbayer
- group: start
  title: ''
  type: DeveloperPortal
  url: https://flox.dev/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://flox.dev/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://flox.dev/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://flox.dev/docs/ai-agents/reference/flox-agent-list
- group: start
  title: ''
  type: GettingStarted
  url: https://flox.dev/docs/ai-agents/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://help.flox.dev/
- group: auth
  href: https://artifacts.apis.io/flox/security/flox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flox/security/flox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flox.dev
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.flox.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.flox.dev/.well-known/skills/index.json
coverage:
  checked: '2026-12-02'
  detail: Provider documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known locations.
  evidence:
  - status: 404
    url: https://api.flox.dev/openapi.json
  - status: 404
    url: https://flox.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Flox is a New York‑based developer‑tools company built on the open‑source Nix package manager. It provides reproducible, governed development environments that span from laptops to CI to production, helping software teams ship faster, eliminate drift, and know exactly what ran and where it came from. Founded in 2018, Flox offers a platform for creating consistent environments across machines and platforms, with features like declarative environment definitions, package management, and integration with CI pipelines.
image: https://flox.dev/og-2026.jpg
json_schemas:
- name: PostTasksRequest
  property_count: 1
  slug: flox-post-tasks-request
jsonld:
- class_count: 1
  name: Flox Context
  property_count: 1
  slug: flox-context
layout: provider
modified: '2026-12-01'
name: Flox
nav: Providers
network: true
overview: 'Flox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Reproducible Environments, Open Source, and CI/CD.


  The Flox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flox''s developer surface includes changelog, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 25 more developer resources.'
plans:
- name: Flox Plans Pricing
  plan_count: 3
  slug: flox-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Flox API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: flox-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 44.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.86
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 50.5
    discoverability: 85.7
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flox/flox-2026-12-08T210110.png
security:
- kind: domain-security
  name: Flox Domain Security
  slug: flox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Flox Trust Center
  slug: flox-trust-center
  summary_line: SOC 2, ISO 27001
slug: flox
tags:
- Company
- Developer Tools
- Reproducible Environments
- Open Source
- CI/CD
website: https://flox.dev
---
