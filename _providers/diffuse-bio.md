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
  band_gated_from: agent-native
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Diffuse Bio Agentic Access
  operation_count: 7
  slug: diffuse-bio-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.diffuse.bio/
  baseurl_source: declared
  description: The Workflow API from Diffuse Bio, for workflow.
  name: Diffuse Bio Workflow API
  slug: diffuse-bio-workflow-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/diffuse-bio/agentic-access/diffuse-bio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/diffuse-bio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/diffuse-bio/rules/diffuse-bio-rules.yml
  title: ''
  type: Spectral
  url: rules/diffuse-bio-rules.yml
- group: design
  href: https://artifacts.apis.io/diffuse-bio/json-ld/diffuse-bio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/diffuse-bio-context.jsonld
- group: design
  href: https://artifacts.apis.io/diffuse-bio/vocabulary/diffuse-bio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/diffuse-bio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/diffuse-bio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/diffuse-bio/data-model/diffuse-bio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/diffuse-bio-data-model.yml
- group: design
  href: https://artifacts.apis.io/diffuse-bio/conventions/diffuse-bio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diffuse-bio-conventions.yml
- group: operate
  href: https://artifacts.apis.io/diffuse-bio/lifecycle/diffuse-bio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/diffuse-bio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diffuse-bio/lifecycle/diffuse-bio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diffuse-bio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diffuse-bio/errors/diffuse-bio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/diffuse-bio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/diffuse-bio/conformance/diffuse-bio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diffuse-bio-conformance.yml
- group: other
  href: https://artifacts.apis.io/diffuse-bio/overlays/diffuse-bio-workflow-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/diffuse-bio-workflow-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/diffuse-bio/well-known/diffuse-bio-app-dover-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/diffuse-bio-app-dover-com-security.txt
- group: agent
  href: https://artifacts.apis.io/diffuse-bio/well-known/diffuse-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diffuse-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/diffuse-bio/hosts/diffuse-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diffuse-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/diffuse-bio/vendors/diffuse-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/diffuse-bio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/diffuse-bio/authentication/diffuse-bio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diffuse-bio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/diffuse-bio/security/diffuse-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diffuse-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://diffuse.bio/
- group: company
  title: ''
  type: Blog
  url: https://diffuse.bio/blog
- group: start
  title: ''
  type: Login
  url: https://app.diffuse.bio/
- group: company
  title: ''
  type: Careers
  url: https://app.dover.com/dover/careers/545c34b3-ffe3-4794-b26b-8e3ab2701f93
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diffuse-bio/
- group: other
  title: ''
  type: X
  url: https://x.com/diffuse_bio
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://app.diffuse.bio/openapi.json
  - status: 401
    url: https://app.dover.com/mcp
  - status: 401
    url: https://app.diffuse.bio/api/graphql
  - status: 401
    url: https://app.diffuse.bio/api/mcp
  - status: 200
    url: https://diffuse.bio/
  reason: partner-login
  state: gated
created: '2026-12-15'
description: Diffuse Bio (diffuse.bio) is a Y Combinator-backed biotechnology company whose scientists build AI to engineer new and useful proteins with unprecedented control and accuracy. It describes itself as building the verification layer for biology, generating verified experimental rewards at the speed and scale required to train AI protein design models, with screening platforms such as RAMAX and ProxyTM. It offers public access to its models through DiffuseSandbox (app.diffuse.bio), a web app for researchers to explore protein binder design, starting with nanobody design using its DSG2-mini model. Its DiffuseSandbox app host publishes a Workflow API (OpenAPI 3.0.3, Swagger UI at app.diffuse.bio/api-docs) for submitting and tracking protein design jobs with an API key.
image: https://cdn.prod.website-files.com/6a8cc7703a1cb456c50e6cd3/6a8cc7703a1cb456c50e6d25_Webclip.png
json_schemas:
- name: JobResponse
  property_count: 14
  slug: diffuse-bio-job-response
- name: SubmitJobRequest
  property_count: 20
  slug: diffuse-bio-submit-job-request
jsonld:
- class_count: 5
  name: Diffuse Bio Context
  property_count: 37
  slug: diffuse-bio-context
layout: provider
modified: '2026-12-15'
name: Diffuse Bio
nav: Providers
network: true
overview: 'Diffuse Bio publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Workflow API. Tagged areas include Company, Biotechnology, Protein Design, Artificial Intelligence, and Drug Discovery.


  The Diffuse Bio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Diffuse Bio''s developer surface includes authentication, engineering blog, and 22 more developer resources.'
plans:
- name: Diffuse Bio Plans Pricing
  plan_count: 0
  slug: diffuse-bio-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Diffuse Bio Rate Limits
  slug: diffuse-bio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Diffuse Bio API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: diffuse-bio-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.15
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.7
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Diffuse Bio Authentication
  slug: diffuse-bio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Diffuse Bio Domain Security
  slug: diffuse-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: diffuse-bio-design-protein-binder
  slug: diffuse-bio-design-protein-binder
  url: https://artifacts.apis.io/diffuse-bio/skills/diffuse-bio-design-protein-binder.md
slug: diffuse-bio
tags:
- Company
- Biotechnology
- Protein Design
- Artificial Intelligence
- Drug Discovery
- Machine Learning
website: https://diffuse.bio/
---
