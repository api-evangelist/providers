---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Facets.cloud provides a platform for AI agents to ship code to production safely and securely. Documentation is available at the developer portal.
  name: Facets Cloud API
  slug: facets-cloud-api-2
- baseURL: https://facetsdemo.console.facets.cloud
  baseurl_source: declared
  description: Facets.cloud API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Facets.cloud API
  slug: facets-cloud-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/facets-cloud/plans/facets-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facets-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/facets-cloud/rules/facets-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/facets-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/facets-cloud/json-ld/facets-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/facets-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/facets-cloud/vocabulary/facets-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/facets-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/facets-cloud/data-model/facets-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/facets-cloud-data-model.yml
- group: auth
  href: https://artifacts.apis.io/facets-cloud/authentication/facets-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/facets-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/facets-cloud/conformance/facets-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/facets-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/facets-cloud/llms/facets-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facets-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/facets-cloud/hosts/facets-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facets-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/facets-cloud/vendors/facets-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facets-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/facets-cloud/packages/facets-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/facets-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/facets-cloud/packages/facets-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/facets-cloud-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.facets.cloud/tos
- group: start
  title: ''
  type: SignUp
  url: https://www.facets.cloud/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.facets.cloud/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.facets.cloud/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Facets-cloud
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.facets.cloud/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.facets.cloud/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.facets.cloud/docs/getting-started/get-your-control-plane-saas
- group: docs
  title: ''
  type: Documentation
  url: https://docs.facets.cloud/
- group: auth
  href: https://artifacts.apis.io/facets-cloud/security/facets-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facets-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.facets.cloud/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facets-cloud/claude-skill-tester
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facets-cloud/flow
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facets-cloud/bx
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facets-cloud/visualise-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facets-cloud/mx
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facets-cloud/flip-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facets-cloud/madal-releases
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facets-cloud/scuffmark
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://facets.cloud/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.facets.cloud/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-01'
  detail: Documentation pages are served as JavaScript-rendered HTML, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.facets.cloud/docs/introduction/getting-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Facets.cloud provides a platform that enables AI agents to ship code to production safely and securely. Founded in 2021 with offices in Bengaluru, India and Lewes, Delaware, the company offers solutions for platform engineering, AI‑assisted development, and automated deployment pipelines. Their services include AI‑driven code generation, environment management, multi‑project standardization, and self‑service developer tools, aimed at reducing manual pipeline overhead and improving reliability.
image: https://www.facets.cloud/assets/og/home.png
json_schemas:
- name: GetCcUiV1ArtifactRoutingRuleStringResponse
  property_count: 8
  slug: facets-cloud-get-cc-ui-v1-artifact-routing-rule-string-response
- name: GetCcUiV1ArtifactsClusterStringResourcetypeStringResourcenam
  property_count: 26
  slug: facets-cloud-get-cc-ui-v1-artifacts-cluster-string-resourcetype-string-resourcenam
- name: PostCcUiV1ArtifactsRegisterResponse
  property_count: 26
  slug: facets-cloud-post-cc-ui-v1-artifacts-register-response
- name: PostCcUiV1ClustersStringResourcetypeStringResourcenameString2
  property_count: 11
  slug: facets-cloud-post-cc-ui-v1-clusters-string-resourcetype-string-resourcename-string2
- name: PutCcUiV1ArtifactRoutingRuleResponse
  property_count: 8
  slug: facets-cloud-put-cc-ui-v1-artifact-routing-rule-response
- name: PutCcUiV1ClustersStringCopyConfigurationsSelectiveResponse
  property_count: 36
  slug: facets-cloud-put-cc-ui-v1-clusters-string-copy-configurations-selective-response
jsonld:
- class_count: 17
  name: Facets Cloud Context
  property_count: 71
  slug: facets-cloud-context
layout: provider
modified: '2026-12-01'
name: Facets.cloud
nav: Providers
network: true
overview: 'Facets.cloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Platform Engineering, DevOps, and Automation.


  The Facets.cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Facets.cloud''s developer surface includes authentication, signup flow, pricing, changelog, engineering blog, getting-started guide, documentation, and 26 more developer resources.'
plans:
- name: Facets.cloud Plans Pricing
  plan_count: 3
  slug: facets-cloud-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Facets.cloud API Rules
  rule_count: 40
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 1
  slug: facets-cloud-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 43.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 44.3
  provenance:
    conformance: first-party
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Facets.cloud Authentication
  slug: facets-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Facets.cloud Domain Security
  slug: facets-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: facets-cloud
tags:
- Company
- Artificial Intelligence
- Platform Engineering
- DevOps
- Automation
website: https://www.facets.cloud/
---
