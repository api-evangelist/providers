---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Percy Agentic Access
  operation_count: 13
  slug: percy-agentic-access
  summary_line: 13 operations · 7 acting
api_count: 1
apis:
- baseURL: https://percy.io/api/v1
  baseurl_source: declared
  description: A build logically groups the test sessions and snapshots of a run.
  name: Percy Builds API
  slug: percy-builds-api
- baseURL: https://percy.io/api/v1
  baseurl_source: declared
  description: A project logically groups builds on Percy.
  name: Percy Projects API
  slug: percy-projects-api
- baseURL: https://percy.io/api/v1
  baseurl_source: declared
  description: Snapshots are the individual visual comparisons within a build.
  name: Percy Snapshots API
  slug: percy-snapshots-api
- baseURL: https://percy.io/api/v1
  baseurl_source: declared
  description: Branchline sync and merge of approved snapshots across branch lines.
  name: Percy Visual Git API
  slug: percy-visual-git-api
artifact_total: 32
asyncapis:
- description: ''
  name: Percy Webhooks
  slug: percy-webhooks
collections:
- collection_type: open
  name: Percy REST Builds API
  slug: open-percy-builds-api
- collection_type: open
  name: Percy REST Builds Projects API
  slug: open-percy-projects-api
- collection_type: open
  name: Percy REST Builds Snapshots API
  slug: open-percy-snapshots-api
- collection_type: open
  name: Percy REST Builds Visual Git API
  slug: open-percy-visual-git-api
- collection_type: open
  name: Percy REST API
  slug: open-percy
common:
- group: design
  href: https://artifacts.apis.io/percy/rules/percy-rules.yml
  title: ''
  type: Spectral
  url: rules/percy-rules.yml
- group: design
  href: https://artifacts.apis.io/percy/json-ld/percy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/percy-context.jsonld
- group: design
  href: https://artifacts.apis.io/percy/vocabulary/percy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/percy-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/percy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/percy/asyncapi/percy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/percy-webhooks.yml
- group: design
  href: https://artifacts.apis.io/percy/data-model/percy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/percy-data-model.yml
- group: design
  href: https://artifacts.apis.io/percy/errors/percy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/percy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/percy/conformance/percy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/percy-conformance.yml
- group: other
  href: https://artifacts.apis.io/percy/hosts/percy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/percy-hosts.yml
- group: build
  href: https://artifacts.apis.io/percy/integrations/percy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/percy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/percy/vendors/percy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/percy-vendors.yml
- group: build
  href: https://artifacts.apis.io/percy/packages/percy-packages.yml
  title: ''
  type: SDKs
  url: packages/percy-packages.yml
- group: build
  href: https://artifacts.apis.io/percy/packages/percy-packages.yml
  title: ''
  type: Packages
  url: packages/percy-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.percy.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://percy.io/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.browserstack.com/docs/percy/sample-build/overview
- group: auth
  href: https://artifacts.apis.io/percy/security/percy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/percy-domain-security.yml
- group: other
  href: https://artifacts.apis.io/percy/capabilities/percy-capability-edges.yml
  title: Percy Business Capability Map
  type: X-CapabilityMap
  url: capabilities/percy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/percy/agentic-access/percy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/percy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/percy/authentication/percy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/percy-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/percy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/browserstack
- group: company
  title: ''
  type: Website
  url: https://percy.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.browserstack.com/docs/percy
- group: commercial
  href: https://artifacts.apis.io/percy/plans/percy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/percy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/percy/rate-limits/percy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/percy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/percy/finops/percy-finops.yml
  title: ''
  type: FinOps
  url: finops/percy-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://percy.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/percy/percy-visual-testing-agent
created: '2026-07-11'
description: Percy is an all-in-one visual testing and review platform, now part of BrowserStack. Test frameworks and CI upload DOM snapshots via the Percy CLI/SDK; Percy renders them across browsers and widths, diffs each against an approved baseline, and surfaces pixel-level visual changes for review and approval. On top of that workflow Percy exposes a documented REST API under https://percy.io/api/v1 for reading and managing Projects, Builds, and Snapshots, plus Visual Git (branchline) sync and merge operations. The snapshot capture/upload path itself is driven by the open-source Percy CLI and SDKs rather than a public REST upload endpoint.
finops:
- has_sources: true
  method: generated
  name: Percy Finops
  primary_unit: ''
  service_category: Software Testing and Quality
  slug: percy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/percy.png
json_schemas:
- name: BranchlineMergeInput
  property_count: 1
  slug: percy-branchline-merge-input
- name: BranchlineSyncInput
  property_count: 5
  slug: percy-branchline-sync-input
- name: BranchlineSyncResponse
  property_count: 1
  slug: percy-branchline-sync-response
- name: BuildListResponse
  property_count: 1
  slug: percy-build-list-response
- name: BuildResponse
  property_count: 1
  slug: percy-build-response
- name: ProjectCreateInput
  property_count: 1
  slug: percy-project-create-input
- name: ProjectResponse
  property_count: 1
  slug: percy-project-response
- name: ProjectUpdateInput
  property_count: 1
  slug: percy-project-update-input
- name: ReviewInput
  property_count: 1
  slug: percy-review-input
- name: SnapshotListResponse
  property_count: 1
  slug: percy-snapshot-list-response
- name: SnapshotResponse
  property_count: 1
  slug: percy-snapshot-response
jsonld:
- class_count: 15
  name: Percy Context
  property_count: 10
  slug: percy-context
layout: provider
modified: '2026-07-11'
name: Percy
nav: Providers
network: true
overview: 'Percy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Builds API, Projects API, Snapshots API, and 1 more. Tagged areas include Visual Testing, Visual Regression, Screenshots, QA, and Testing.


  The Percy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Percy''s developer surface includes pricing, getting-started guide, authentication, documentation, engineering blog, and 24 more developer resources.'
plans:
- name: Percy Plans Pricing
  plan_count: 3
  slug: percy-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Percy Rate Limits
  slug: percy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Percy API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: percy-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.8
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 14.9
    contract_governance: 35.6
    contract_quality: 21.5
    developer_ergonomics: 51.7
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/percy/percy-2026-09-02T151040.png
security:
- kind: authentication
  name: Percy Authentication
  slug: percy-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Percy Domain Security
  slug: percy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: percy-project-create-and-get
  slug: percy-project-create-and-get
  url: https://artifacts.apis.io/percy/skills/percy-project-create-and-get.md
- name: percy-review-build
  slug: percy-review-build
  url: https://artifacts.apis.io/percy/skills/percy-review-build.md
- name: percy-sync-merge-branchline
  slug: percy-sync-merge-branchline
  url: https://artifacts.apis.io/percy/skills/percy-sync-merge-branchline.md
slug: percy
tags:
- Visual Testing
- Visual Regression
- Screenshots
- QA
- Testing
- CI/CD
- BrowserStack
- Developer Tools
website: https://percy.io
---
