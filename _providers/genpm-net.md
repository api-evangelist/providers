---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GenPM provides a platform to inject source code, AI rules, and MCP configuration into projects. Documentation is available at the developer portal.
  name: GenPM API
  slug: genpm-api
- description: 'GenPM API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: GenPM API
  slug: genpm-net-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/genpm-net/rules/genpm-net-rules.yml
  title: ''
  type: Spectral
  url: rules/genpm-net-rules.yml
- group: design
  href: https://artifacts.apis.io/genpm-net/json-ld/genpm-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genpm-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/genpm-net/vocabulary/genpm-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genpm-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/genpm-net/data-model/genpm-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genpm-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/genpm-net/conformance/genpm-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genpm-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genpm-net/llms/genpm-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genpm-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/genpm-net/well-known/genpm-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genpm-net-security.txt
- group: agent
  href: https://artifacts.apis.io/genpm-net/well-known/genpm-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genpm-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/genpm-net/hosts/genpm-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genpm-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/genpm-net/vendors/genpm-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genpm-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genpm.net/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://genpm.net/status
- group: auth
  title: ''
  type: Security
  url: https://genpm.net/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genpm.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://genpm.net/p/@core/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://genpm.net/p/@core/media
- group: start
  title: ''
  type: Login
  url: https://genpm.net/login
- group: company
  title: ''
  type: Blog
  url: https://genpm.net/p/@core/blog
- group: auth
  href: https://artifacts.apis.io/genpm-net/security/genpm-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/genpm-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/genpm-net/security/genpm-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genpm-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genpm.net/
- group: docs
  title: ''
  type: Documentation
  url: https://genpm.net/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://genpm.net/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://genpm.net/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GenPM-net
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/genpm-net/claude-plugin
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL contracts were found; only MCP endpoint is available.
  evidence:
  - status: 405
    url: https://api.genpm.net/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GenPM provides a platform to inject source code, AI rules, and MCP configuration into projects from immutable Git commits. It offers package search, documentation, MCP tools, and publishing capabilities, enabling developers to manage architecture components efficiently and securely.
image: https://genpm.net/og/home-en.png
json_schemas:
- name: PostBillingCheckoutRequest
  property_count: 1
  slug: genpm-net-post-billing-checkout-request
- name: PostBillingCheckoutResponse
  property_count: 1
  slug: genpm-net-post-billing-checkout-response
jsonld:
- class_count: 2
  name: Genpm Net Context
  property_count: 2
  slug: genpm-net-context
layout: provider
modified: '2026-11-09'
name: GenPM
nav: Providers
network: true
overview: 'GenPM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Modules, Packages, Payments, CMS, and Artificial Intelligence.


  The GenPM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GenPM''s developer surface includes pricing, engineering blog, documentation, getting-started guide, and 22 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: GenPM API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: genpm-net-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 19.5
      score: 21.7
      weight: 0.15
    base: 34.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.64
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 38.8
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genpm-net/genpm-net-2026-12-08T211716.png
security:
- kind: domain-security
  name: GenPM Domain Security
  slug: genpm-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GenPM Vulnerability Disclosure
  slug: genpm-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: genpm-net
tags:
- Modules
- Packages
- Payments
- CMS
- Artificial Intelligence
website: https://genpm.net/
---
