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
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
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
  score: 22.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.biodock.ai/api/external
  baseurl_source: declared
  description: Submitting, tracking, and downloading analysis jobs
  name: Biodock Analysis Jobs API
  phrasing_intents:
  - id: listAnalysisJobs
    intent: List my analysis jobs
    question: What analysis jobs have I submitted?
  - id: submitAnalysisJob
    intent: Submit an analysis job
    question: How do I run a published analysis pipeline on my files?
  - id: fetchAnalysisJob
    intent: Check an analysis job's progress
    question: Has my analysis job finished?
  - id: submitDownloadMasksJob
    intent: Generate masks data for an analysis job
    question: How do I get the masks data after an analysis job?
  - id: fetchDownloadMasksJob
    intent: Check masks generation progress
    question: Are the masks for my analysis job ready?
  phrasing_ops: 5
  slug: biodock-analysis-jobs-api
- baseURL: https://app.biodock.ai/api/external
  baseurl_source: declared
  description: API key verification
  name: Biodock Auth API
  phrasing_intents:
  - id: checkApiKey
    intent: Check an API key
    question: Is my API key valid?
  phrasing_ops: 1
  slug: biodock-auth-api
- baseURL: https://app.biodock.ai/api/external
  baseurl_source: declared
  description: Uploading and listing Biodock Filesystem items
  name: Biodock Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file to the filesystem
    question: How do I upload a large image file to Biodock?
  - id: listFilesystemItems
    intent: List files and folders in the filesystem
    question: What files are in my Biodock folder?
  phrasing_ops: 2
  slug: biodock-files-api
- baseURL: https://app.biodock.ai/api/external
  baseurl_source: declared
  description: Listing published analysis pipelines
  name: Biodock Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List published analysis pipelines
    question: Which analysis pipelines have I published?
  phrasing_ops: 1
  slug: biodock-pipelines-api
artifact_total: 15
collections:
- collection_type: open
  name: Biodock Public Analysis Jobs API
  slug: open-biodock-analysis-jobs-api
- collection_type: open
  name: Biodock Public Analysis Jobs Auth API
  slug: open-biodock-auth-api
- collection_type: open
  name: Biodock Public Analysis Jobs Files API
  slug: open-biodock-files-api
- collection_type: open
  name: Biodock Public Analysis Jobs Pipelines API
  slug: open-biodock-pipelines-api
common:
- group: other
  href: https://artifacts.apis.io/biodock/capabilities/biodock-capability-edges.yml
  title: Biodock Business Capability Map
  type: CapabilityMap
  url: capabilities/biodock-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.biodock.ai/rss/
- group: company
  title: ''
  type: Website
  url: https://www.biodock.ai/
- group: agent
  href: https://artifacts.apis.io/biodock/mcp/biodock-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/biodock-mcp.yml
- group: other
  href: https://artifacts.apis.io/biodock/overlays/biodock-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/biodock-public-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.biodock.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.biodock.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.biodock.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.biodock.ai/
- group: company
  title: ''
  type: Blog
  url: https://blog.biodock.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://biodock.statuspage.io/
- group: operate
  title: ''
  type: Support
  url: https://www.biodock.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biodock.ai/termsprivacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biodock.ai/termsprivacy
- group: auth
  title: ''
  type: Security
  url: https://www.biodock.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.biodock.ai/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.biodock.ai/security
- group: agent
  href: https://artifacts.apis.io/biodock/llms/biodock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biodock-llms.txt
- group: design
  href: https://artifacts.apis.io/biodock/lifecycle/biodock-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/biodock-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/biodock/conformance/biodock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/biodock-conformance.yml
- group: auth
  href: https://artifacts.apis.io/biodock/security/biodock-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/biodock-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/biodock/security/biodock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biodock-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/biodock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/biodock/terms/biodock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biodock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biodock/privacy/biodock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biodock-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biodock/compliance/biodock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/biodock-compliance.yml
created: '2026-07-17'
description: Biodock is an AI platform that makes deep learning easy to train, run, and interpret on biological and microscopy images, dramatically accelerating R&D image analysis. Researchers upload microscopy images, label and train fully-automated deep AI models in a visual labeler (no code required), and run those models across large datasets to segment, classify, and quantify objects such as cells - producing results comparable to flow cytometry along with downloadable object-level and aggregate data. Biodock is used by academic labs and Fortune 500 biopharma and life-science organizations, and is SOC 2 Type II and ISO 27001 certified. Beyond the visual app, Biodock exposes a public REST API (beta) for uploading files to the Biodock Filesystem, submitting analysis jobs against published pipelines, tracking job progress, and downloading results and segmentation masks - so analysis can be scripted and integrated into internal tools and imaging pipelines.
image: https://cdn.prod.website-files.com/63213d26df394911486f698e/637bb41c1cac3a4ded2e9f23_SEOImage.jpg
layout: provider
modified: '2026-10-06'
name: Biodock
nav: Providers
network: true
overview: 'Biodock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analysis Jobs API, Auth API, Files API, and 1 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Image Analysis, and Microscopy.


  The Biodock catalog on APIs.io includes 1 Spectral governance ruleset.


  Biodock''s developer surface includes documentation, signup flow, engineering blog, support, and 22 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Biodock API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: biodock-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.05
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 56.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 45.0
  provenance:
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
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/biodock/biodock-2026-07-25T203036.png
security:
- kind: authentication
  name: Biodock Authentication
  slug: biodock-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Biodock Domain Security
  slug: biodock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Biodock Vulnerability Disclosure
  slug: biodock-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Biodock Trust Center
  slug: biodock-trust-center
  summary_line: SOC 2 Type II, SOC 3, ISO 27001
skill_count: 2
skills:
- name: Manage the Biodock Filesystem
  slug: biodock-manage-files
  url: https://artifacts.apis.io/biodock/skills/biodock-manage-files.md
- name: Upload images and run a Biodock analysis
  slug: biodock-upload-and-analyze
  url: https://artifacts.apis.io/biodock/skills/biodock-upload-and-analyze.md
slug: biodock
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Image Analysis
- Microscopy
- Life Sciences
- Biotechnology
- Computer Vision
- Cell Analysis
- Research
website: https://www.biodock.ai/
---
