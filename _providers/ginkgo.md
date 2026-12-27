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
  - '{''url'': ''https://www.ginkgobioworks.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.ginkgo.bio/ — a different registrable domain (ginkgobioworks.com -> ginkgo.bio), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Async, job-polling REST API for running inference on public and Ginkgo-proprietary biological foundation models — protein/DNA masked language modeling and mean-embedding generation. Authenticated with
  name: Ginkgo AI Model API
  slug: ginkgo-ai-model-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.ginkgobioworks.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ginkgobioworks.github.io/ginkgo-ai-client/
- group: docs
  title: ''
  type: Documentation
  url: https://ginkgobioworks.github.io/ginkgo-ai-client/
- group: docs
  title: ''
  type: APIReference
  url: https://ginkgobioworks.github.io/ginkgo-ai-client/api_reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://ginkgobioworks.github.io/ginkgo-ai-client/
- group: start
  title: ''
  type: SignUp
  url: https://models.ginkgobioworks.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ginkgobioworks
- group: build
  href: https://artifacts.apis.io/ginkgo/packages/ginkgo-packages.yml
  title: ''
  type: Packages
  url: packages/ginkgo-packages.yml
- group: build
  href: https://artifacts.apis.io/ginkgo/packages/ginkgo-packages.yml
  title: ''
  type: SDKs
  url: packages/ginkgo-packages.yml
- group: auth
  href: https://artifacts.apis.io/ginkgo/authentication/ginkgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ginkgo-authentication.yml
- group: design
  href: https://artifacts.apis.io/ginkgo/conventions/ginkgo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ginkgo-conventions.yml
- group: design
  href: https://artifacts.apis.io/ginkgo/errors/ginkgo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ginkgo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ginkgo/lifecycle/ginkgo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ginkgo-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ginkgo/mcp/ginkgo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ginkgo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ginkgo/security/ginkgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ginkgo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ginkgo/llms/ginkgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ginkgo-llms.txt
created: '2026-07-17'
description: 'Ginkgo Bioworks is a synthetic biology company operating autonomous labs and a horizontal platform for engineering biology. Its public developer surface is the Ginkgo AI Model API (api.ginkgobioworks.ai), which runs inference on public and Ginkgo-proprietary biological foundation models — protein and DNA masked language models and embedding models such as ESM2 (650M/3B), ginkgo-aa0-650M, and ginkgo-maskedlm-3utr-v1. The API is an async, job-polling REST service: callers POST a transform request, receive a job result URL, and poll until the job completes. Authentication is via an x-api-key header, credits and keys are issued from the models portal, and an official Python client (ginkgo-ai-client) is published to PyPI. Ginkgo was surfaced as a Felicis portfolio company and enriched into the API Evangelist network.'
image: https://www.ginkgobioworks.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Ginkgo Bioworks
nav: Providers
network: true
overview: 'Ginkgo Bioworks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Synthetic Biology, Biotechnology, Artificial Intelligence, and Machine Learning.


  Ginkgo Bioworks'' developer surface includes documentation, API reference, getting-started guide, signup flow, authentication, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 18.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ginkgo/ginkgo-2026-07-25T215827.png
security:
- kind: authentication
  name: Ginkgo Bioworks Authentication
  slug: ginkgo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ginkgo Bioworks Domain Security
  slug: ginkgo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ginkgo
tags:
- Company
- Synthetic Biology
- Biotechnology
- Artificial Intelligence
- Machine Learning
- Protein Models
- Bioinformatics
- Inference
website: https://www.ginkgobioworks.com
---
