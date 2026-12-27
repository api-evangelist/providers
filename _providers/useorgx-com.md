---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 2
  name: OrgX Agentic Access
  operation_count: 67
  slug: useorgx-com-agentic-access
  summary_line: 67 operations · 32 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Account-free error codes, request schemas, and closed vocabularies for v1
  name: OrgX API discovery API
  slug: useorgx-com-api-discovery-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Register produced work against the entity it belongs to
  name: OrgX Artifacts API
  slug: useorgx-com-artifacts-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Estimate, showcase, checkout, and payment event operations for Content Studio
  name: OrgX Content Studio API
  slug: useorgx-com-content-studio-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Shadow-only domain controller status and reconciliation
  name: OrgX Controllers API
  slug: useorgx-com-controllers-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Resolve the calling credential, the workspaces it reaches, and what it may do
  name: OrgX Credential API
  slug: useorgx-com-credential-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Raise decisions for human ruling and read their state
  name: OrgX Decisions API
  slug: useorgx-com-decisions-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Claim durable event fingerprints so duplicate triggers fire once
  name: OrgX Deduplication API
  slug: useorgx-com-deduplication-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Wizard and deep-search workflow discovery over connected company sources
  name: OrgX Discovery runs API
  slug: useorgx-com-discovery-runs-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Mission-compatible Episode read adapters
  name: OrgX Episodes API
  slug: useorgx-com-episodes-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Replayable, workspace-scoped accepted ledger events
  name: OrgX Events API
  slug: useorgx-com-events-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Ledger-backed stage handoffs between operating-process stages
  name: OrgX Handoffs API
  slug: useorgx-com-handoffs-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Organize related work around an outcome
  name: OrgX Initiatives API
  slug: useorgx-com-initiatives-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Preview and run an initiative launch through its spend gates
  name: OrgX Launches API
  slug: useorgx-com-launches-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Pause, resume, retry, or cancel work hierarchy nodes and runs
  name: OrgX Lifecycle API
  slug: useorgx-com-lifecycle-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Derived, rebuildable Operating Map projection over the process ledger
  name: OrgX Operating map API
  slug: useorgx-com-operating-map-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Evidence-backed company workflow/process lifecycle
  name: OrgX Operating processes API
  slug: useorgx-com-operating-processes-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Workspace-scoped, rebuildable read projections over OrgX sources
  name: OrgX Projections API
  slug: useorgx-com-projections-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Authenticated, workspace-scoped import into the hosted receipt ledger
  name: OrgX Receipt import API
  slug: useorgx-com-receipt-import-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Account-free Agent Work Receipt schema discovery and conformance
  name: OrgX Receipt validation API
  slug: useorgx-com-receipt-validation-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Control agent runs with pause, resume, cancel, and rollback
  name: OrgX Runs API
  slug: useorgx-com-runs-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Create accountable work and complete it with evidence
  name: OrgX Work API
  slug: useorgx-com-work-api
- baseURL: https://useorgx.com/api/v1
  baseurl_source: declared
  description: Account-free evaluation of time, agents, systems, authority, and accountability boundaries
  name: OrgX Workload diagnosis API
  slug: useorgx-com-workload-diagnosis-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/useorgx-com/capabilities/useorgx-com-capability-edges.yml
  title: OrgX Business Capability Map
  type: CapabilityMap
  url: capabilities/useorgx-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/useorgx-com/agentic-access/useorgx-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/useorgx-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/useorgx-com/plans/useorgx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/useorgx-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/useorgx-com/rules/useorgx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/useorgx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/useorgx-com/json-ld/useorgx-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/useorgx-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/useorgx-com/vocabulary/useorgx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useorgx-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/useorgx-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/useorgx-com/data-model/useorgx-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useorgx-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/useorgx-com/cli/useorgx-com-cli.yml
  title: ''
  type: CLI
  url: cli/useorgx-com-cli.yml
- group: design
  href: https://artifacts.apis.io/useorgx-com/conventions/useorgx-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/useorgx-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/useorgx-com/conventions/useorgx-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/useorgx-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/useorgx-com/authentication/useorgx-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useorgx-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/useorgx-com/errors/useorgx-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/useorgx-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/useorgx-com/conformance/useorgx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useorgx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useorgx-com/llms/useorgx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useorgx-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/useorgx-com/well-known/useorgx-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/useorgx-com-security.txt
- group: agent
  href: https://artifacts.apis.io/useorgx-com/well-known/useorgx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useorgx-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/useorgx-com/hosts/useorgx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useorgx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/useorgx-com/vendors/useorgx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useorgx-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useorgx.com/terms
- group: operate
  title: ''
  type: Support
  url: https://useorgx.com/support
- group: auth
  title: ''
  type: Security
  url: https://useorgx.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://useorgx.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useorgx.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://useorgx.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/useorgx
- group: operate
  title: ''
  type: ChangeLog
  url: https://useorgx.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://useorgx.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.useorgx.com/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.useorgx.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.useorgx.com/docs/api/overview.md
- group: auth
  href: https://artifacts.apis.io/useorgx-com/security/useorgx-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/useorgx-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/useorgx-com/security/useorgx-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/useorgx-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/useorgx-com/security/useorgx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useorgx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useorgx.com/
created: '2026-11-27'
description: OrgX provides a platform that lets teams harness AI agents for work while keeping human oversight. It offers goal setting, verification, and guardrails so that AI‑generated outputs are reviewed and approved before execution. The service integrates with ChatGPT, Claude, and other agents, turning their drafts into vetted actions. OrgX targets enterprises seeking to automate repetitive tasks, improve decision‑making, and maintain compliance by recording who accepted each AI‑driven result.
image: https://useorgx.com/opengraph-image?2fc7295b2cfb53c5
json_schemas:
- name: Agent Work Receipt v0.1
  property_count: 16
  slug: useorgx-com-agent-work-receipt
- name: ArtifactCreateRequest
  property_count: 16
  slug: useorgx-com-artifact-create-request
- name: InitiativeProposalRequest
  property_count: 11
  slug: useorgx-com-initiative-proposal-request
- name: LegacyEntityBatchSummary
  property_count: 9
  slug: useorgx-com-legacy-entity-batch-summary
- name: WorkloadDiagnosisRequest
  property_count: 2
  slug: useorgx-com-workload-diagnosis-request
- name: WorkloadDiagnosisResponse
  property_count: 11
  slug: useorgx-com-workload-diagnosis-response
jsonld:
- class_count: 120
  name: Useorgx Com Context
  property_count: 419
  slug: useorgx-com-context
layout: provider
modified: '2026-11-27'
name: OrgX
nav: Providers
network: true
overview: 'OrgX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including API discovery API, Artifacts API, Content Studio API, and 19 more. Tagged areas include Artificial Intelligence, Automation, Enterprise, Workflows, and Compliance.


  The OrgX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OrgX''s developer surface includes CLI, authentication, support, pricing, changelog, engineering blog, getting-started guide, and 28 more developer resources.'
plans:
- name: OrgX Plans Pricing
  plan_count: 5
  slug: useorgx-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: OrgX API Rules
  rule_count: 67
  severity_counts:
    error: 49
    hint: 0
    info: 5
    warn: 13
  slug: useorgx-com-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OrgX Authentication
  slug: useorgx-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OrgX Domain Security
  slug: useorgx-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OrgX Vulnerability Disclosure
  slug: useorgx-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: OrgX Trust Center
  slug: useorgx-com-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: useorgx-com-controller-reconcile
  slug: useorgx-com-controller-reconcile
  url: https://artifacts.apis.io/useorgx-com/skills/useorgx-com-controller-reconcile.md
- name: useorgx-com-create-artifact
  slug: useorgx-com-create-artifact
  url: https://artifacts.apis.io/useorgx-com/skills/useorgx-com-create-artifact.md
- name: useorgx-com-fetch-projections
  slug: useorgx-com-fetch-projections
  url: https://artifacts.apis.io/useorgx-com/skills/useorgx-com-fetch-projections.md
- name: useorgx-com-operating-process-workflow
  slug: useorgx-com-operating-process-workflow
  url: https://artifacts.apis.io/useorgx-com/skills/useorgx-com-operating-process-workflow.md
- name: useorgx-com-workflow
  slug: useorgx-com-workflow
  url: https://artifacts.apis.io/useorgx-com/skills/useorgx-com-workflow.md
slug: useorgx-com
tags:
- Artificial Intelligence
- Automation
- Enterprise
- Workflows
- Compliance
website: https://useorgx.com/
---
