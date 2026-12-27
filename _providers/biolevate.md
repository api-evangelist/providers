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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Biolevate Agentic Access
  operation_count: 52
  slug: biolevate-agentic-access
  summary_line: 52 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: Conversational agent jobs
  name: Biolevate Agent API
  slug: biolevate-agent-api
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: Collection resource management
  name: Biolevate Collections API
  slug: biolevate-collections-api
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: Extraction resource management
  name: Biolevate Extraction API
  slug: biolevate-extraction-api
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: EliseFile resource management
  name: Biolevate Files API
  slug: biolevate-files-api
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: Find similar files locally and via remote bibliographic search
  name: Biolevate Find similar files API
  slug: biolevate-find-similar-files-api
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: Multi-dimensional (entity / schema-based) extraction resource management
  name: Biolevate Multi-Dimensional Extraction API
  slug: biolevate-multi-dimensional-extraction-api
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: File and folder operations on storage providers
  name: Biolevate Provider Items API
  slug: biolevate-provider-items-api
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: Storage provider management (read-only)
  name: Biolevate Providers API
  slug: biolevate-providers-api
- baseURL: https://api-docs.biolevatecloud.com
  baseurl_source: declared
  description: Question Answering resource management
  name: Biolevate Question Answering API
  slug: biolevate-question-answering-api
artifact_total: 25
collections:
- collection_type: open
  name: Biolevate Agent API
  slug: open-biolevate-agent-api
- collection_type: open
  name: Biolevate Agent Collections API
  slug: open-biolevate-collections-api
- collection_type: open
  name: Biolevate Agent Extraction API
  slug: open-biolevate-extraction-api
- collection_type: open
  name: Biolevate Agent Files API
  slug: open-biolevate-files-api
- collection_type: open
  name: Biolevate Agent Find similar files API
  slug: open-biolevate-find-similar-files-api
- collection_type: open
  name: Biolevate Agent Multi-Dimensional Extraction API
  slug: open-biolevate-multi-dimensional-extraction-api
- collection_type: open
  name: Biolevate Agent Provider Items API
  slug: open-biolevate-provider-items-api
- collection_type: open
  name: Biolevate Agent Providers API
  slug: open-biolevate-providers-api
- collection_type: open
  name: Biolevate Agent Question Answering API
  slug: open-biolevate-question-answering-api
common:
- group: other
  href: https://artifacts.apis.io/biolevate/capabilities/biolevate-capability-edges.yml
  title: Biolevate Business Capability Map
  type: CapabilityMap
  url: capabilities/biolevate-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/biolevate/openapi/_original/biolevate-api-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/biolevate-api-original.json
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.biolevatecloud.com/biolevateapi/intro
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.biolevatecloud.com/biolevateapi/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.biolevatecloud.com/biolevateapi/intro
- group: auth
  href: https://artifacts.apis.io/biolevate/authentication/biolevate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/biolevate-authentication.yml
- group: build
  href: https://artifacts.apis.io/biolevate/packages/biolevate-packages.yml
  title: ''
  type: Packages
  url: packages/biolevate-packages.yml
- group: build
  href: https://artifacts.apis.io/biolevate/packages/biolevate-packages.yml
  title: ''
  type: SDKs
  url: packages/biolevate-packages.yml
- group: build
  href: https://artifacts.apis.io/biolevate/cli/biolevate-cli.yml
  title: ''
  type: CLI
  url: cli/biolevate-cli.yml
- group: agent
  href: https://artifacts.apis.io/biolevate/mcp/biolevate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/biolevate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/biolevate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/biolevate/agentic-access/biolevate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/biolevate-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/biolevate/llms/biolevate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biolevate-llms.txt
- group: other
  href: https://artifacts.apis.io/biolevate/overlays/biolevate-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/biolevate-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/biolevate/conventions/biolevate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/biolevate-conventions.yml
- group: design
  href: https://artifacts.apis.io/biolevate/conventions/biolevate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/biolevate-conventions.yml
- group: design
  href: https://artifacts.apis.io/biolevate/errors/biolevate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/biolevate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/biolevate/data-model/biolevate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/biolevate-data-model.yml
- group: design
  href: https://artifacts.apis.io/biolevate/conformance/biolevate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/biolevate-conformance.yml
- group: design
  href: https://artifacts.apis.io/biolevate/lifecycle/biolevate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/biolevate-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/biolevate/changelog/biolevate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/biolevate-changelog.yml
- group: agent
  href: https://artifacts.apis.io/biolevate/well-known/biolevate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biolevate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/biolevate/security/biolevate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biolevate-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Biolevate
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@biolevate
- group: operate
  title: ''
  type: Support
  url: https://www.biolevate.com/pages/contactus
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biolevate.com/pages/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biolevate.notion.site/Website-Privacy-Policy-2c535244d8944dc99267cfd23a3d452d
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/biolevate
- group: company
  title: ''
  type: Website
  url: https://www.biolevate.com/
created: '2026-07-17'
description: 'Biolevate is an AI Knowledge Platform accelerating life sciences. Its Elise platform connects to an organization''s document storage backends (S3, Azure, GCS, SharePoint, SFTP, local), indexes documents with AI, and runs asynchronous Question Answering, Extraction, Multi-Dimensional (entity/tabular) Extraction, Find-Similar and Agent jobs over them. Target workflows span regulatory affairs, R&D, industry and post-market: systematic literature review, Clinical Study Report (CSR) and CTD assisted generation, batch-record quality control, results extraction, HTA support, pharmacovigilance PSUR updates and regulatory intelligence. Biolevate ships a public REST API (OpenAPI 3.1), a Python SDK (`biolevate`) and a CLI (`ozk`). Backed by EQT Ventures.'
image: https://framerusercontent.com/assets/GUqkPx2LWkYnIeiiO2bjRIzJfo.png
layout: provider
modified: '2026-07-18'
name: Biolevate
nav: Providers
network: true
overview: 'Biolevate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent API, Collections API, Extraction API, and 6 more. Tagged areas include Company, Artificial Intelligence, Life Sciences, Regulatory Affairs, and Document Intelligence.


  The Biolevate catalog on APIs.io includes 1 Spectral governance ruleset.


  Biolevate''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, engineering blog, and 23 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Biolevate API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 7
  slug: biolevate-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.02
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 56.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/biolevate/biolevate-2026-07-25T203041.png
security:
- kind: authentication
  name: Biolevate Authentication
  slug: biolevate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Biolevate Domain Security
  slug: biolevate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Extract typed metadata from documents
  slug: biolevate-extract-metadata
  url: https://artifacts.apis.io/biolevate/skills/biolevate-extract-metadata.md
- name: Index a document and ask questions
  slug: biolevate-index-and-ask
  url: https://artifacts.apis.io/biolevate/skills/biolevate-index-and-ask.md
- name: Organize indexed files into a collection
  slug: biolevate-organize-collection
  url: https://artifacts.apis.io/biolevate/skills/biolevate-organize-collection.md
slug: biolevate
tags:
- Company
- Artificial Intelligence
- Life Sciences
- Regulatory Affairs
- Document Intelligence
- Knowledge Management
- Pharmaceuticals
- Machine Learning
website: https://www.biolevate.com/
---
