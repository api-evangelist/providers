---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    operation_distinctiveness: false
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
  score: 16.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Ashr platform, documented at https://ashr.io/agent/docs/
  name: Ashr API
  slug: ashr-api-2
- baseURL: https://api.ashr.io
  baseurl_source: declared
  description: Ashr API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Ashr API
  slug: ashr-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/ashr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ashr/rules/ashr-rules.yml
  title: ''
  type: Spectral
  url: rules/ashr-rules.yml
- group: design
  href: https://artifacts.apis.io/ashr/json-ld/ashr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ashr-context.jsonld
- group: design
  href: https://artifacts.apis.io/ashr/vocabulary/ashr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ashr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ashr/data-model/ashr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ashr-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ashr/security/ashr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ashr-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ashr/conformance/ashr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ashr-conformance.yml
- group: other
  href: https://artifacts.apis.io/ashr/hosts/ashr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ashr-hosts.yml
- group: build
  href: https://artifacts.apis.io/ashr/integrations/ashr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ashr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ashr/vendors/ashr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ashr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ashr/security/ashr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ashr-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ashr/plans/ashr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ashr-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ashr/security/ashr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ashr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ashr.io
- group: docs
  title: ''
  type: Documentation
  url: https://ashr.io/docs/python-sdk/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://ashr.io/docs/python-sdk/overview/
- group: company
  title: ''
  type: Blog
  url: https://ashr.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://ashr.io/#pricing
- group: start
  title: ''
  type: Login
  url: https://lab.ashr.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ashr.io/user_agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ashr.io/privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:support@ashr.io
- group: auth
  href: https://artifacts.apis.io/ashr/authentication/ashr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ashr-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/ashr/terms/ashr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ashr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ashr/privacy/ashr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ashr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ashr/eligibility/ashr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ashr-eligibility.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://api.ashr.io/mcp
  - status: 403
    url: https://ashr.io/mcp
  - status: 200
    url: https://ashr.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Ashr (Ashr Labs) is a testing and evaluation platform for AI agents. It lets teams test agents in real environments, generate realistic user-journey datasets, run graded evaluations across text, voice, image, and file modalities, catch regressions, and monitor agents in production. Ashr integrates as a Python or TypeScript SDK (pip install ashr-labs) into an existing codebase, exposing an AshrLabsClient plus EvalRunner and RunBuilder to fetch a dataset, run it against your agent, submit results for server-side grading, poll graded metrics, and trace production runs. The hosted Ashr Labs console at lab.ashr.io provides datasets, test timelines, prompt versioning, and analytics. Founded by Shreyas Kaps and Rohan Kulkarni; Y Combinator Winter 2026; based in San Francisco.
image: https://ashr.io/ashr_transparent.png
json_schemas:
- name: PostTestingPlatformApiV1TracesRequest
  property_count: 1
  slug: ashr-post-testing-platform-api-v1-traces-request
jsonld:
- class_count: 1
  name: Ashr Context
  property_count: 1
  slug: ashr-context
layout: provider
modified: '2026-07-18'
name: Ashr
nav: Providers
network: true
overview: 'Ashr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Testing, Evaluation, and Observability.


  The Ashr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ashr''s developer surface includes documentation, getting-started guide, engineering blog, pricing, support, authentication, and 20 more developer resources.'
plans:
- name: Ashr Plans Pricing
  plan_count: 0
  slug: ashr-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Ashr API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: ashr-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 33.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.22
  coverage:
    artifact_dirs: 29
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 45.8
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ashr/ashr-2026-07-25T201424.png
security:
- kind: authentication
  name: Ashr Authentication
  slug: ashr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ashr Domain Security
  slug: ashr-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ashr Vulnerability Disclosure
  slug: ashr-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: chat
  slug: ashr-chat
  url: https://artifacts.apis.io/ashr/skills/ashr-chat.md
slug: ashr
tags:
- Company
- AI Agents
- Agent Testing
- Evaluation
- Observability
- LLM
- Developer Tools
- SDK
website: https://ashr.io
---
