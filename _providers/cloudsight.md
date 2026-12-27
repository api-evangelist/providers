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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CloudSight Agentic Access
  operation_count: 3
  slug: cloudsight-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.cloudsight.ai/v1
  baseurl_source: declared
  description: Submit images for recognition and retrieve the resulting annotation.
  name: CloudSight Images API
  slug: cloudsight-images-api
artifact_total: 7
collections:
- collection_type: open
  name: CloudSight Images API
  slug: open-cloudsight-images-api
common:
- group: company
  title: ''
  type: Blog
  url: https://cloudsight.ai/blog/
- group: other
  href: https://artifacts.apis.io/cloudsight/overlays/cloudsight-images-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudsight-images-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/cloudsight/security/cloudsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudsight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudsight.ai
- group: docs
  title: ''
  type: Documentation
  url: https://cloudsight.docs.apiary.io
- group: operate
  title: ''
  type: Support
  url: https://cloudsight.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudsight
- group: start
  title: ''
  type: Login
  url: https://cloudsight.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudsight.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudsight.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/cloudsight/authentication/cloudsight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudsight-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudsight/conventions/cloudsight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudsight-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudsight/errors/cloudsight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudsight-problem-types.yml
- group: build
  href: https://artifacts.apis.io/cloudsight/examples/cloudsight-images-examples.yml
  title: ''
  type: Examples
  url: examples/cloudsight-images-examples.yml
- group: design
  href: https://artifacts.apis.io/cloudsight/data-model/cloudsight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudsight-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudsight/conformance/cloudsight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudsight-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloudsight/lifecycle/cloudsight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudsight-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cloudsight/changelog/cloudsight-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudsight-changelog.yml
- group: start
  href: https://artifacts.apis.io/cloudsight/sandbox/cloudsight-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cloudsight-sandbox.yml
- group: build
  href: https://artifacts.apis.io/cloudsight/packages/cloudsight-packages.yml
  title: ''
  type: Packages
  url: packages/cloudsight-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudsight/packages/cloudsight-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudsight-packages.yml
- group: agent
  href: https://artifacts.apis.io/cloudsight/mcp/cloudsight-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cloudsight-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudsight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cloudsight/agentic-access/cloudsight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudsight-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/cloudsight/llms/cloudsight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudsight-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloudsight/terms/cloudsight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudsight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudsight/privacy/cloudsight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudsight-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/cloudsight/ai-preferences/cloudsight-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudsight-ai-preferences.yml
created: '2026-08-09'
description: CloudSight Inc. is a computer-vision company that sells general-purpose image understanding as a single, simple REST API. A client POSTs an image — as a multipart upload, a base64 data URI, or a remote image URL — and receives a token; polling that token returns a natural-language caption describing what is in the picture, together with skip reasons (blurry, dark, bright, offensive, unsure) and content flags (adult) when the image cannot be described. The company grew out of the CamFind visual-search app, also ships an on-device SDK, and lists a whole-scene recognition model on Google Cloud Marketplace. The public API contract is published as an API Blueprint on Apiary and is backed by first-party client libraries for Ruby, Python, Go, Elixir and Objective-C.
image: https://cloudsight.ai/static/img/favicons/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: CloudSight
nav: Providers
network: true
overview: 'CloudSight publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Images API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Computer Vision, and Image Recognition.


  The CloudSight catalog on APIs.io includes 1 Spectral governance ruleset.


  CloudSight''s developer surface includes engineering blog, documentation, support, authentication, code examples, changelog, sandbox, and 21 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: CloudSight API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: cloudsight-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.32
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 61.0
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cloudsight/cloudsight-2026-08-17T080822.png
security:
- kind: authentication
  name: CloudSight Authentication
  slug: cloudsight-authentication
  summary_line: apiKey/oauth1 · 2 schemes
- kind: domain-security
  name: CloudSight Domain Security
  slug: cloudsight-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Describe an image with CloudSight
  slug: cloudsight-describe-an-image
  url: https://artifacts.apis.io/cloudsight/skills/cloudsight-describe-an-image.md
slug: cloudsight
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Computer Vision
- Image Recognition
- Image Captioning
- Classification
- Media
website: https://cloudsight.ai
---
