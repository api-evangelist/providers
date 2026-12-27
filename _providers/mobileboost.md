---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: MobileBoost Agentic Access
  operation_count: 35
  slug: mobileboost-agentic-access
  summary_line: 35 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mobileboost.io
  baseurl_source: declared
  description: The Audit API from MobileBoost, for audit.
  name: MobileBoost Audit API
  slug: mobileboost-audit-api
- baseURL: https://api.mobileboost.io
  baseurl_source: declared
  description: The Builds API from MobileBoost, for builds.
  name: MobileBoost Builds API
  slug: mobileboost-builds-api
- baseURL: https://api.mobileboost.io
  baseurl_source: declared
  description: The Runs API from MobileBoost, for runs.
  name: MobileBoost Runs API
  slug: mobileboost-runs-api
- baseURL: https://api.mobileboost.io
  baseurl_source: declared
  description: The Settings API from MobileBoost, for settings.
  name: MobileBoost Settings API
  slug: mobileboost-settings-api
- baseURL: https://api.mobileboost.io
  baseurl_source: declared
  description: The Tests API from MobileBoost, for tests.
  name: MobileBoost Tests API
  slug: mobileboost-tests-api
- baseURL: https://api.mobileboost.io
  baseurl_source: declared
  description: The UploadBuild API from MobileBoost, for uploadbuild.
  name: MobileBoost Upload Build API
  slug: mobileboost-uploadbuild-api
- baseURL: https://api.mobileboost.io
  baseurl_source: declared
  description: The Usage API from MobileBoost, for usage.
  name: MobileBoost Usage API
  slug: mobileboost-usage-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/mobileboost/agentic-access/mobileboost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mobileboost-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mobileboost/rules/mobileboost-rules.yml
  title: ''
  type: Spectral
  url: rules/mobileboost-rules.yml
- group: design
  href: https://artifacts.apis.io/mobileboost/json-ld/mobileboost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mobileboost-context.jsonld
- group: design
  href: https://artifacts.apis.io/mobileboost/vocabulary/mobileboost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mobileboost-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mobileboost/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mobileboost/data-model/mobileboost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mobileboost-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mobileboost/changelog/mobileboost-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mobileboost-changelog.yml
- group: auth
  href: https://artifacts.apis.io/mobileboost/authentication/mobileboost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobileboost-authentication.yml
- group: design
  href: https://artifacts.apis.io/mobileboost/errors/mobileboost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mobileboost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mobileboost/conformance/mobileboost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mobileboost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mobileboost/llms/mobileboost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobileboost-llms.txt
- group: agent
  href: https://artifacts.apis.io/mobileboost/well-known/mobileboost-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobileboost-well-known.yml
- group: other
  href: https://artifacts.apis.io/mobileboost/hosts/mobileboost-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mobileboost-hosts.yml
- group: other
  href: https://artifacts.apis.io/mobileboost/vendors/mobileboost-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mobileboost-vendors.yml
- group: build
  href: https://artifacts.apis.io/mobileboost/packages/mobileboost-packages.yml
  title: ''
  type: SDKs
  url: packages/mobileboost-packages.yml
- group: build
  href: https://artifacts.apis.io/mobileboost/packages/mobileboost-packages.yml
  title: ''
  type: Packages
  url: packages/mobileboost-packages.yml
- group: start
  title: ''
  type: Login
  url: https://platform.mobileboost.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mobileboost.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.mobileboost.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mobileboost.io/ai-sdet/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mobileboost.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mobileboost.io/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/mobileboost/security/mobileboost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobileboost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mobileboost.io
created: '2026-12-21'
description: MobileBoost provides AI‑driven test automation for mobile applications, offering an AI SDET that writes, runs, and heals test code across iOS and Android. Their platform integrates with CI pipelines, enabling PR‑based testing on real devices, and includes a device cloud API and MCP server. Backed by Y Combinator, MobileBoost serves enterprises like Duolingo and Lyft, reducing manual regression testing by up to 70% and accelerating release cycles. The service includes documentation, quickstarts, and a blog with case studies and product comparisons.
json_schemas:
- name: Create
  property_count: 12
  slug: mobileboost-create
- name: ExecuteTest
  property_count: 15
  slug: mobileboost-execute-test
- name: GenerateTests
  property_count: 10
  slug: mobileboost-generate-tests
- name: Test
  property_count: 19
  slug: mobileboost-test
- name: Update
  property_count: 13
  slug: mobileboost-update
- name: VisualDriftGroup
  property_count: 8
  slug: mobileboost-visual-drift-group
jsonld:
- class_count: 35
  name: Mobileboost Context
  property_count: 119
  slug: mobileboost-context
layout: provider
modified: '2026-12-21'
name: MobileBoost
nav: Providers
network: true
overview: 'MobileBoost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Audit API, Builds API, Runs API, and 4 more. Tagged areas include Company, Artificial Intelligence, Test Automation, Mobile, and CI.


  The MobileBoost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MobileBoost''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: MobileBoost API Rules
  rule_count: 50
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 11
  slug: mobileboost-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 50.6
    discoverability: 69.6
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MobileBoost Authentication
  slug: mobileboost-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MobileBoost Domain Security
  slug: mobileboost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: mobileboost-create-and-execute-test
  slug: mobileboost-create-and-execute-test
  url: https://artifacts.apis.io/mobileboost/skills/mobileboost-create-and-execute-test.md
slug: mobileboost
tags:
- Company
- Artificial Intelligence
- Test Automation
- Mobile
- CI
- Software-as-a-Service
website: https://www.mobileboost.io
---
