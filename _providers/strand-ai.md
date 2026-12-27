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
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Strand AI Agentic Access
  operation_count: 11
  slug: strand-ai-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.strandai.com/api/v1
  baseurl_source: declared
  description: The Jobs API from Strand AI — 4 operation(s) for jobs.
  name: Strand AI Jobs API
  slug: strand-ai-jobs-api
- baseURL: https://app.strandai.com/api/v1
  baseurl_source: declared
  description: The Predict API from Strand AI — 2 operation(s) for predict.
  name: Strand AI Predict API
  slug: strand-ai-predict-api
- baseURL: https://app.strandai.com/api/v1
  baseurl_source: declared
  description: The Samples API from Strand AI — 3 operation(s) for samples.
  name: Strand AI Samples API
  slug: strand-ai-samples-api
- baseURL: https://app.strandai.com/api/v1
  baseurl_source: declared
  description: The Uploads API from Strand AI — 2 operation(s) for uploads.
  name: Strand AI Uploads API
  slug: strand-ai-uploads-api
artifact_total: 15
collections:
- collection_type: open
  name: Strand AI Platform Jobs API
  slug: open-strand-ai-jobs-api
- collection_type: open
  name: Strand AI Platform Jobs Predict API
  slug: open-strand-ai-predict-api
- collection_type: open
  name: Strand AI Platform Jobs Samples API
  slug: open-strand-ai-samples-api
- collection_type: open
  name: Strand AI Platform Jobs Uploads API
  slug: open-strand-ai-uploads-api
common:
- group: other
  href: https://artifacts.apis.io/strand-ai/capabilities/strand-ai-capability-edges.yml
  title: Strand AI Business Capability Map
  type: CapabilityMap
  url: capabilities/strand-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/strand-ai/plans/strand-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strand-ai-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://strandai.com/feed.xml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.strandai.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strandai.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.strandai.com/api-reference/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.strandai.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.strandai.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.strandai.com/sign-in?requestAccess
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Strand-AI
- group: company
  title: ''
  type: Website
  url: https://strandai.com
- group: agent
  href: https://artifacts.apis.io/strand-ai/llms/strand-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strand-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/strand-ai/authentication/strand-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strand-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/strand-ai/security/strand-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strand-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/strand-ai/agentic-access/strand-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/strand-ai-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/strand-ai/packages/strand-ai-packages.yml
  title: ''
  type: Packages
  url: packages/strand-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/strand-ai/packages/strand-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/strand-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/strand-ai/mcp/strand-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/strand-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/strand-ai/overlays/strand-ai-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/strand-ai-platform-overlay.yaml
- group: design
  href: https://artifacts.apis.io/strand-ai/conformance/strand-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strand-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/strand-ai/errors/strand-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/strand-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/strand-ai/lifecycle/strand-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/strand-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/strand-ai/lifecycle/strand-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/strand-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/strand-ai/conventions/strand-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strand-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/strand-ai/changelog/strand-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/strand-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/strand-ai/data-model/strand-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/strand-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/strand-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strand-ai/slack-channel-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/strand-ai/figma-slides-mcp
created: '2026-07-17'
description: Strand AI (YC W26) builds multimodal foundation models for spatial biology that predict missing patient bio-data from the data a patient already has. Its Lattice model turns a single H&E-stained whole-slide image into per-pixel predictions for a panel of protein markers, recovering spatial protein signal without running multiplex immunofluorescence. The Strand Platform API is a production REST surface (https://app.strandai.com/api/v1) for uploading whole-slide images, estimating and submitting Lattice inference jobs, streaming job status over Server-Sent Events, and downloading OME-Zarr results as AnnData (Python) or SpatialExperiment (R). Access is invite-only, authenticated with organization-scoped bearer API keys, and metered in credits (1 credit per 224x224-px patch per marker). Official Python (strand-sdk) and R (strandai) clients are published. Outputs are for research and hypothesis generation, not clinical use.
image: https://avatars.githubusercontent.com/u/252118542?v=4
layout: provider
modified: '2026-10-06'
name: Strand AI
nav: Providers
network: true
overview: 'Strand AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Jobs API, Predict API, Samples API, and 1 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Life Sciences, and Spatial Biology.


  The Strand AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Strand AI''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, authentication, changelog, and 22 more developer resources.'
plans:
- name: Strand AI Plans Pricing
  plan_count: 0
  slug: strand-ai-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Strand AI API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 3
  slug: strand-ai-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.09
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 52.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/strand-ai/strand-ai-2026-09-02T160944.png
security:
- kind: authentication
  name: Strand AI Authentication
  slug: strand-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Strand AI Domain Security
  slug: strand-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Manage sample retention and recovery
  slug: strand-ai-manage-retention
  url: https://artifacts.apis.io/strand-ai/skills/strand-ai-manage-retention.md
- name: Predict protein markers from an H&E slide
  slug: strand-ai-predict-markers
  url: https://artifacts.apis.io/strand-ai/skills/strand-ai-predict-markers.md
slug: strand-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Life Sciences
- Spatial Biology
- Bioinformatics
- Drug Discovery
- Foundation Models
- Digital Pathology
- Healthcare
website: https://strandai.com
---
