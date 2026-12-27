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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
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
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for generating and previewing email markdown content.
  name: EmailMD API
  slug: emailmd-api
- description: 'emailmd API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: emailmd API
  slug: emailmd-dev-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/emailmd-dev/rules/emailmd-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/emailmd-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/emailmd-dev/vocabulary/emailmd-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emailmd-dev-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/emailmd-dev/cli/emailmd-dev-cli.yml
  title: ''
  type: CLI
  url: cli/emailmd-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/emailmd-dev/conformance/emailmd-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailmd-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emailmd-dev/llms/emailmd-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailmd-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/emailmd-dev/hosts/emailmd-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emailmd-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/emailmd-dev/vendors/emailmd-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emailmd-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/emailmd-dev/packages/emailmd-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/emailmd-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/emailmd-dev/packages/emailmd-dev-packages.yml
  title: ''
  type: Packages
  url: packages/emailmd-dev-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.emailmd.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.emailmd.dev/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.emailmd.dev/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/emailmd-dev/security/emailmd-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailmd-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emailmd.dev/
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found despite accessible documentation.
  evidence:
  - status: 404
    url: https://www.emailmd.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: emailmd provides a platform that turns Markdown into responsive, email‑safe HTML, offering a library of templates, a visual builder, and an API for developers to generate and preview emails across clients. The service emphasizes ease of use, customization, and AI‑assisted drafting, catering to marketers and developers alike.
layout: provider
modified: '2026-11-06'
name: emailmd
nav: Providers
network: true
overview: 'emailmd is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Markdown, Templates, and Builder.


  The emailmd catalog on APIs.io includes 1 Spectral governance ruleset.


  emailmd''s developer surface includes CLI, documentation, API reference, getting-started guide, and 10 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: emailmd API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: emailmd-dev-rules
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 19.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 14
    catalog_earned: 30.8
    catalog_earned_first_party: 0.0
    catalog_gap: 84.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 44.2
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: emailmd Domain Security
  slug: emailmd-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emailmd-dev
tags:
- Email
- Markdown
- Templates
- Builder
website: https://emailmd.dev/
---
