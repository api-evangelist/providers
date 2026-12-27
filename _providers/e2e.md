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
  - sandbox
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
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: e2e Agentic Access
  operation_count: 37
  slug: e2e-agentic-access
  summary_line: 37 operations · 20 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Api Keys API from e2e, for api keys.
  name: e2e Api Keys API
  slug: e2e-api-keys-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Invitations API from e2e, for invitations.
  name: e2e Invitations API
  slug: e2e-invitations-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Me API from e2e, for me.
  name: e2e Me API
  slug: e2e-me-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Members API from e2e, for members.
  name: e2e Members API
  slug: e2e-members-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Organization API from e2e, for organization.
  name: e2e Organization API
  slug: e2e-organization-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Organization Slugs API from e2e, for organization slugs.
  name: e2e Organization Slugs API
  slug: e2e-organization-slugs-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Organizations API from e2e, for organizations.
  name: e2e Organizations API
  slug: e2e-organizations-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Personal Organization API from e2e, for personal organization.
  name: e2e Personal Organization API
  slug: e2e-personal-organization-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Projects API from e2e, for projects.
  name: e2e Projects API
  slug: e2e-projects-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Provider Keys API from e2e, for provider keys.
  name: e2e Provider Keys API
  slug: e2e-provider-keys-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Runs API from e2e, for runs.
  name: e2e Runs API
  slug: e2e-runs-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The Usage API from e2e, for usage.
  name: e2e Usage API
  slug: e2e-usage-api
- baseURL: https://api.e2e.com
  baseurl_source: declared
  description: The User API from e2e, for user.
  name: e2e User API
  slug: e2e-user-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/e2e/agentic-access/e2e-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/e2e-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/e2e/rules/e2e-rules.yml
  title: ''
  type: Spectral
  url: rules/e2e-rules.yml
- group: design
  href: https://artifacts.apis.io/e2e/json-ld/e2e-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/e2e-context.jsonld
- group: design
  href: https://artifacts.apis.io/e2e/vocabulary/e2e-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/e2e-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/e2e/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/e2e/data-model/e2e-data-model.yml
  title: ''
  type: DataModel
  url: data-model/e2e-data-model.yml
- group: build
  href: https://artifacts.apis.io/e2e/cli/e2e-cli.yml
  title: ''
  type: CLI
  url: cli/e2e-cli.yml
- group: operate
  href: https://artifacts.apis.io/e2e/changelog/e2e-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/e2e-changelog.yml
- group: start
  href: https://artifacts.apis.io/e2e/sandbox/e2e-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/e2e-sandbox.yml
- group: design
  href: https://artifacts.apis.io/e2e/errors/e2e-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/e2e-problem-types.yml
- group: design
  href: https://artifacts.apis.io/e2e/conformance/e2e-conformance.yml
  title: ''
  type: Conformance
  url: conformance/e2e-conformance.yml
- group: agent
  href: https://artifacts.apis.io/e2e/llms/e2e-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/e2e-llms.txt
- group: other
  href: https://artifacts.apis.io/e2e/hosts/e2e-hosts.yml
  title: ''
  type: Hosts
  url: hosts/e2e-hosts.yml
- group: other
  href: https://artifacts.apis.io/e2e/vendors/e2e-vendors.yml
  title: ''
  type: Vendors
  url: vendors/e2e-vendors.yml
- group: build
  href: https://artifacts.apis.io/e2e/packages/e2e-packages.yml
  title: ''
  type: SDKs
  url: packages/e2e-packages.yml
- group: build
  href: https://artifacts.apis.io/e2e/packages/e2e-packages.yml
  title: ''
  type: Packages
  url: packages/e2e-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://e2e.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://e2e.com/team
- group: docs
  title: ''
  type: Documentation
  url: https://e2e.com/docs
- group: company
  title: ''
  type: Blog
  url: https://e2e.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://e2e.com/docs/reference/app
- group: start
  title: ''
  type: GettingStarted
  url: https://e2e.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/e2e/authentication/e2e-authentication.yml
  title: ''
  type: Authentication
  url: authentication/e2e-authentication.yml
- group: auth
  href: https://artifacts.apis.io/e2e/security/e2e-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/e2e-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://e2e.com
created: '2026-12-15'
description: e2e provides a software verification layer for the agentic coding era, offering an open‑source framework that enables end‑to‑end testing across web, mobile, and desktop applications. It helps developers ensure reliability and correctness of AI‑driven code by automating integration, UI, and performance checks, and integrates with CI pipelines for continuous quality assurance.
image: https://e2e.com/assets/share/e2e-og-image.png
json_schemas:
- name: DeclareFilesRequest
  property_count: 2
  slug: e2e-declare-files-request
- name: DeclareFilesResponse
  property_count: 2
  slug: e2e-declare-files-response
- name: HeartbeatRunRequest
  property_count: 3
  slug: e2e-heartbeat-run-request
- name: IngestEventsRequest
  property_count: 3
  slug: e2e-ingest-events-request
- name: StartRunResponse
  property_count: 8
  slug: e2e-start-run-response
- name: UsageResponse
  property_count: 5
  slug: e2e-usage-response
jsonld:
- class_count: 62
  name: E2E Context
  property_count: 134
  slug: e2e-context
layout: provider
modified: '2026-12-15'
name: e2e
nav: Providers
network: true
overview: 'e2e publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Api Keys API, Invitations API, Me API, and 10 more. Tagged areas include Company, Software, Verification, Artificial Intelligence, and Testing.


  The e2e catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  e2e''s developer surface includes CLI, changelog, sandbox, documentation, engineering blog, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: e2e API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 4
  slug: e2e-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 43.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.42
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: e2e Authentication
  slug: e2e-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: e2e Domain Security
  slug: e2e-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: e2e-run-project-workflow
  slug: e2e-run-project-workflow
  url: https://artifacts.apis.io/e2e/skills/e2e-run-project-workflow.md
slug: e2e
tags:
- Company
- Software
- Verification
- Artificial Intelligence
- Testing
website: https://e2e.com
---
