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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 7
  name: Vorticity Agentic Access
  operation_count: 46
  slug: vorticity-agentic-access
  summary_line: 46 operations · 28 acting · 7 human-in-the-loop
api_count: 3
apis:
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Addusertodb API from Vorticity, for addusertodb.
  name: Vorticity Addusertodb API
  slug: vorticity-addusertodb-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Api Key API from Vorticity, for api key.
  name: Vorticity Api Key API
  slug: vorticity-api-key-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Databank API from Vorticity, for databank.
  name: Vorticity Databank API
  slug: vorticity-databank-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Health API from Vorticity, for health.
  name: Vorticity Health API
  slug: vorticity-health-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Info API from Vorticity, for info.
  name: Vorticity Info API
  slug: vorticity-info-api
- baseURL: https://5uftseufe1.execute-api.us-east-2.amazonaws.com/prod/
  baseurl_source: declared
  description: The Margin API from Vorticity, for margin.
  name: Vorticity Margin API
  slug: vorticity-margin-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Qrcode API from Vorticity, for qrcode.
  name: Vorticity Qrcode API
  slug: vorticity-qrcode-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Retrieve API from Vorticity, for retrieve.
  name: Vorticity Retrieve API
  slug: vorticity-retrieve-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Stop API from Vorticity, for stop.
  name: Vorticity Stop API
  slug: vorticity-stop-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Stripe API from Vorticity, for stripe.
  name: Vorticity Stripe API
  slug: vorticity-stripe-api
- baseURL: https://98i2es6mi4.execute-api.us-west-2.amazonaws.com/prod
  baseurl_source: declared
  description: The Submit API from Vorticity, for submit.
  name: Vorticity Submit API
  slug: vorticity-submit-api
- baseURL: https://5uftseufe1.execute-api.us-east-2.amazonaws.com/prod/
  baseurl_source: declared
  description: The Var API from Vorticity, for var.
  name: Vorticity Var API
  slug: vorticity-var-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/vorticity/agentic-access/vorticity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vorticity-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vorticity/rules/vorticity-rules.yml
  title: ''
  type: Spectral
  url: rules/vorticity-rules.yml
- group: design
  href: https://artifacts.apis.io/vorticity/json-ld/vorticity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vorticity-context.jsonld
- group: design
  href: https://artifacts.apis.io/vorticity/vocabulary/vorticity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vorticity-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vorticity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vorticity/data-model/vorticity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vorticity-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vorticity/changelog/vorticity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vorticity-changelog.yml
- group: design
  href: https://artifacts.apis.io/vorticity/conventions/vorticity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vorticity-conventions.yml
- group: design
  href: https://artifacts.apis.io/vorticity/lifecycle/vorticity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vorticity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vorticity/errors/vorticity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vorticity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vorticity/conformance/vorticity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vorticity-conformance.yml
- group: other
  href: https://artifacts.apis.io/vorticity/hosts/vorticity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vorticity-hosts.yml
- group: build
  href: https://artifacts.apis.io/vorticity/integrations/vorticity-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vorticity-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vorticity/vendors/vorticity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vorticity-vendors.yml
- group: build
  href: https://artifacts.apis.io/vorticity/packages/vorticity-packages.yml
  title: ''
  type: SDKs
  url: packages/vorticity-packages.yml
- group: build
  href: https://artifacts.apis.io/vorticity/packages/vorticity-packages.yml
  title: ''
  type: Packages
  url: packages/vorticity-packages.yml
- group: auth
  href: https://artifacts.apis.io/vorticity/authentication/vorticity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vorticity-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://vorticity.xyz/
- group: auth
  href: https://artifacts.apis.io/vorticity/security/vorticity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vorticity-domain-security.yml
- group: operate
  title: ''
  type: FAQ
  url: https://pyrite9.com/faq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VORTICITY-INC
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/vorticity
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vorticity.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vorticity.xyz/privacy
- group: operate
  title: ''
  type: Contact
  url: https://vorticity.xyz/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vorticityinc/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vorticity.xyz/privacy
created: '2026-12-24'
description: 'Vorticity, Inc. (Redwood City, California; Y Combinator-backed) designs silicon for scientific computing. Its Pyrite9 Scientific Processing Unit (SPU) is a processor co-designed with its compiler for high-precision FP64/FP32 simulation and memory bandwidth, programmed with a CUDA-style C++ kernel language through an open-source SDK and offered today through a partnership program. Before the SPU, Vorticity ran GPU-accelerated engines as hosted REST APIs: Plutus, a Value-at-Risk and margin risk engine, and Asclepius, a molecular dynamics simulation engine, both documented with OpenAPI specifications published in its VORTICITY-INC GitHub organization.'
image: https://pyrite9.com/og-image.jpg
json_schemas:
- name: AnalysisCreateParams
  property_count: 6
  slug: vorticity-analysis-create-params
- name: BoxCreateParams
  property_count: 17
  slug: vorticity-box-create-params
- name: Corr-Submit
  property_count: 7
  slug: vorticity-corr-submit
- name: FileCreateParams
  property_count: 5
  slug: vorticity-file-create-params
- name: HS-Submit-Margin
  property_count: 8
  slug: vorticity-hs-submit-margin
- name: HS-Submit
  property_count: 8
  slug: vorticity-hs-submit
- name: JobCreateParams
  property_count: 13
  slug: vorticity-job-create-params
- name: Job
  property_count: 2
  slug: vorticity-job
- name: MC-Submit-Margin
  property_count: 8
  slug: vorticity-mc-submit-margin
- name: MC-Submit
  property_count: 8
  slug: vorticity-mc-submit
jsonld:
- class_count: 16
  name: Vorticity Context
  property_count: 62
  slug: vorticity-context
layout: provider
modified: '2026-12-24'
name: Vorticity
nav: Providers
network: true
overview: 'Vorticity publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Addusertodb API, Api Key API, Databank API, and 9 more. Tagged areas include Company, Scientific Computing, Semiconductors, High Performance Computing, and Simulation.


  The Vorticity catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vorticity''s developer surface includes changelog, authentication, FAQ, and 24 more developer resources.'
plans:
- name: Vorticity Plans Pricing
  plan_count: 0
  slug: vorticity-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Vorticity Rate Limits
  slug: vorticity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Vorticity API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 6
  slug: vorticity-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.82
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 41.3
    discoverability: 71.4
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vorticity Authentication
  slug: vorticity-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Vorticity Domain Security
  slug: vorticity-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: vorticity-run-md-analysis
  slug: vorticity-run-md-analysis
  url: https://artifacts.apis.io/vorticity/skills/vorticity-run-md-analysis.md
- name: vorticity-run-md-simulation
  slug: vorticity-run-md-simulation
  url: https://artifacts.apis.io/vorticity/skills/vorticity-run-md-simulation.md
slug: vorticity
tags:
- Company
- Scientific Computing
- Semiconductors
- High Performance Computing
- Simulation
- Risk Management
- Molecular Dynamics
- GPU Computing
website: https://vorticity.xyz/
---
