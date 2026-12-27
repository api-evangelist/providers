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
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.artifact.engineer/api/v1
  baseurl_source: declared
  description: 'The Artifact REST API v1 gives programmatic access to an organization''s Artifact data: list projects, diagrams, variants, releases and harnesses; export BOMs, Connections Tables and netlists as JSON o'
  name: Artifact API
  slug: artifact-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/artifact-engineer/capabilities/artifact-engineer-capability-edges.yml
  title: Artifact Business Capability Map
  type: CapabilityMap
  url: capabilities/artifact-engineer-capability-edges.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://artifact.engineer/toolbox/roadmap
- group: design
  href: https://artifacts.apis.io/artifact-engineer/rules/artifact-engineer-rules.yml
  title: ''
  type: Spectral
  url: rules/artifact-engineer-rules.yml
- group: design
  href: https://artifacts.apis.io/artifact-engineer/json-ld/artifact-engineer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/artifact-engineer-context.jsonld
- group: design
  href: https://artifacts.apis.io/artifact-engineer/vocabulary/artifact-engineer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/artifact-engineer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/artifact-engineer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/artifact-engineer/data-model/artifact-engineer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/artifact-engineer-data-model.yml
- group: design
  href: https://artifacts.apis.io/artifact-engineer/conventions/artifact-engineer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artifact-engineer-conventions.yml
- group: auth
  href: https://artifacts.apis.io/artifact-engineer/authentication/artifact-engineer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artifact-engineer-authentication.yml
- group: design
  href: https://artifacts.apis.io/artifact-engineer/lifecycle/artifact-engineer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/artifact-engineer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/artifact-engineer/errors/artifact-engineer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/artifact-engineer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/artifact-engineer/conformance/artifact-engineer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artifact-engineer-conformance.yml
- group: other
  href: https://artifacts.apis.io/artifact-engineer/hosts/artifact-engineer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artifact-engineer-hosts.yml
- group: build
  href: https://artifacts.apis.io/artifact-engineer/integrations/artifact-engineer-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/artifact-engineer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/artifact-engineer/vendors/artifact-engineer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artifact-engineer-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.artifact.engineer/
- group: auth
  href: https://artifacts.apis.io/artifact-engineer/security/artifact-engineer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artifact-engineer-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.artifact.engineer/tutorials
- group: docs
  title: ''
  type: APIReference
  url: https://app.artifact.engineer/api/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.artifact.engineer/tutorials/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.artifact.engineer/updates
- group: start
  title: ''
  type: Login
  url: https://app.artifact.engineer/
- group: company
  title: ''
  type: Careers
  url: https://www.artifact.engineer/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/artifact-engineer
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ArtifactEngr
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCuEYTMeOng5KnBM_JXH4hCw
created: '2026-12-09'
description: Artifact builds a collaborative, version-controlled electrical system design (ECAD) tool for hardware teams in automotive, aerospace, robotics and other mission-critical domains, covering wiring diagrams, harness design, component libraries, releases, BOMs and NX/Onshape CAD links. The Artifact REST API (v1) exposes projects, diagrams, variants, releases, harnesses and the component library for export as JSON or CSV, plus write endpoints for library items and NX-routed harness lengths. Backed by Y Combinator.
image: https://artifact.engineer/og-image.png
json_schemas:
- name: PostApiV1HarnessesLengthsUpdateRequest
  property_count: 5
  slug: artifact-engineer-post-api-v1-harnesses-lengths-update-request
- name: PostApiV1LibraryCreateRequest
  property_count: 3
  slug: artifact-engineer-post-api-v1-library-create-request
- name: PostApiV1LibraryUpdateRequest
  property_count: 2
  slug: artifact-engineer-post-api-v1-library-update-request
jsonld:
- class_count: 3
  name: Artifact Engineer Context
  property_count: 7
  slug: artifact-engineer-context
layout: provider
modified: '2026-12-09'
name: Artifact
nav: Providers
network: true
overview: 'Artifact is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electrical Design, ECAD, Hardware Engineering, and Wire Harness.


  The Artifact catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Artifact''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, YouTube channel, and 20 more developer resources.'
plans:
- name: Artifact Plans Pricing
  plan_count: 0
  slug: artifact-engineer-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Artifact Rate Limits
  slug: artifact-engineer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Artifact API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: artifact-engineer-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 26.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.28
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Artifact Authentication
  slug: artifact-engineer-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Artifact Domain Security
  slug: artifact-engineer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: export-released-bom
  slug: artifact-engineer-export-released-bom
  url: https://artifacts.apis.io/artifact-engineer/skills/artifact-engineer-export-released-bom.md
- name: manage-library-items
  slug: artifact-engineer-manage-library-items
  url: https://artifacts.apis.io/artifact-engineer/skills/artifact-engineer-manage-library-items.md
- name: sync-nx-harness-lengths
  slug: artifact-engineer-sync-nx-harness-lengths
  url: https://artifacts.apis.io/artifact-engineer/skills/artifact-engineer-sync-nx-harness-lengths.md
slug: artifact-engineer
tags:
- Company
- Electrical Design
- ECAD
- Hardware Engineering
- Wire Harness
- CAD
- Engineering Software
website: https://www.artifact.engineer/
---
