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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 4
  name: BlindInsight Agentic Access
  operation_count: 127
  slug: blindinsight-agentic-access
  summary_line: 127 operations · 81 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The accounts API from BlindInsight — 10 operation(s) for accounts.
  name: BlindInsight Accounts API
  slug: blindinsight-accounts-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The blindllm API from BlindInsight — 4 operation(s) for blindllm.
  name: BlindInsight Blindllm API
  slug: blindinsight-blindllm-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The blindllm-queries API from BlindInsight — 2 operation(s) for blindllm-queries.
  name: BlindInsight Blindllm Queries API
  slug: blindinsight-blindllm-queries-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The csrf API from BlindInsight — 1 operation(s) for csrf.
  name: BlindInsight Csrf API
  slug: blindinsight-csrf-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The datasets API from BlindInsight — 3 operation(s) for datasets.
  name: BlindInsight Datasets API
  slug: blindinsight-datasets-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The delete-jobs API from BlindInsight — 1 operation(s) for delete-jobs.
  name: BlindInsight Delete Jobs API
  slug: blindinsight-delete-jobs-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The files API from BlindInsight — 2 operation(s) for files.
  name: BlindInsight Files API
  slug: blindinsight-files-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The grants API from BlindInsight — 2 operation(s) for grants.
  name: BlindInsight Grants API
  slug: blindinsight-grants-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The identities API from BlindInsight — 2 operation(s) for identities.
  name: BlindInsight Identities API
  slug: blindinsight-identities-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The jobs API from BlindInsight — 2 operation(s) for jobs.
  name: BlindInsight Jobs API
  slug: blindinsight-jobs-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The materials API from BlindInsight — 8 operation(s) for materials.
  name: BlindInsight Materials API
  slug: blindinsight-materials-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The organizations API from BlindInsight — 15 operation(s) for organizations.
  name: BlindInsight Organizations API
  slug: blindinsight-organizations-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The records API from BlindInsight — 5 operation(s) for records.
  name: BlindInsight Records API
  slug: blindinsight-records-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The requests API from BlindInsight — 4 operation(s) for requests.
  name: BlindInsight Requests API
  slug: blindinsight-requests-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The schemas API from BlindInsight — 4 operation(s) for schemas.
  name: BlindInsight Schemas API
  slug: blindinsight-schemas-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The status API from BlindInsight — 1 operation(s) for status.
  name: BlindInsight Status API
  slug: blindinsight-status-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The token API from BlindInsight — 3 operation(s) for token.
  name: BlindInsight Token API
  slug: blindinsight-token-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The users API from BlindInsight — 4 operation(s) for users.
  name: BlindInsight Users API
  slug: blindinsight-users-api
- baseURL: https://api.app.blindinsight.io
  baseurl_source: declared
  description: The ws API from BlindInsight — 1 operation(s) for ws.
  name: BlindInsight Ws API
  slug: blindinsight-ws-api
artifact_total: 46
asyncapis:
- description: Real-time progress channel for asynchronous Blind Insight ingest/upload jobs. After starting a batch upload (POST /api/jobs/upload/) or a large resumable file upload (POST /api/files/), clients receiv
  name: Blind Insight Jobs WebSocket
  slug: blindinsight-jobs-asyncapi
collections:
- collection_type: open
  name: Blind Insight REST accounts API
  slug: open-blindinsight-accounts-api
- collection_type: open
  name: Blind Insight REST accounts blindllm API
  slug: open-blindinsight-blindllm-api
- collection_type: open
  name: Blind Insight REST accounts blindllm-queries API
  slug: open-blindinsight-blindllm-queries-api
- collection_type: open
  name: Blind Insight REST accounts csrf API
  slug: open-blindinsight-csrf-api
- collection_type: open
  name: Blind Insight REST accounts datasets API
  slug: open-blindinsight-datasets-api
- collection_type: open
  name: Blind Insight REST accounts delete-jobs API
  slug: open-blindinsight-delete-jobs-api
- collection_type: open
  name: Blind Insight REST accounts files API
  slug: open-blindinsight-files-api
- collection_type: open
  name: Blind Insight REST accounts grants API
  slug: open-blindinsight-grants-api
- collection_type: open
  name: Blind Insight REST accounts identities API
  slug: open-blindinsight-identities-api
- collection_type: open
  name: Blind Insight REST accounts jobs API
  slug: open-blindinsight-jobs-api
- collection_type: open
  name: Blind Insight REST accounts materials API
  slug: open-blindinsight-materials-api
- collection_type: open
  name: Blind Insight REST accounts organizations API
  slug: open-blindinsight-organizations-api
- collection_type: open
  name: Blind Insight REST accounts records API
  slug: open-blindinsight-records-api
- collection_type: open
  name: Blind Insight REST accounts requests API
  slug: open-blindinsight-requests-api
- collection_type: open
  name: Blind Insight REST accounts schemas API
  slug: open-blindinsight-schemas-api
- collection_type: open
  name: Blind Insight REST accounts status API
  slug: open-blindinsight-status-api
- collection_type: open
  name: Blind Insight REST accounts token API
  slug: open-blindinsight-token-api
- collection_type: open
  name: Blind Insight REST accounts users API
  slug: open-blindinsight-users-api
- collection_type: open
  name: Blind Insight REST accounts ws API
  slug: open-blindinsight-ws-api
common:
- group: other
  href: https://artifacts.apis.io/blindinsight/overlays/blindinsight-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/blindinsight-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/blindinsight/security/blindinsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blindinsight-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/blindinsight/agentic-access/blindinsight-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blindinsight-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blindinsight/authentication/blindinsight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blindinsight-authentication.yml
- group: build
  href: https://artifacts.apis.io/blindinsight/packages/blindinsight-packages.yml
  title: ''
  type: Packages
  url: packages/blindinsight-packages.yml
- group: build
  href: https://artifacts.apis.io/blindinsight/packages/blindinsight-packages.yml
  title: ''
  type: SDKs
  url: packages/blindinsight-packages.yml
- group: build
  href: https://artifacts.apis.io/blindinsight/cli/blindinsight-cli.yml
  title: ''
  type: CLI
  url: cli/blindinsight-cli.yml
- group: design
  href: https://artifacts.apis.io/blindinsight/errors/blindinsight-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blindinsight-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blindinsight/conventions/blindinsight-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blindinsight-conventions.yml
- group: design
  href: https://artifacts.apis.io/blindinsight/data-model/blindinsight-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blindinsight-data-model.yml
- group: design
  href: https://artifacts.apis.io/blindinsight/conformance/blindinsight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blindinsight-conformance.yml
- group: docs
  href: https://artifacts.apis.io/blindinsight/asyncapi/blindinsight-jobs-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/blindinsight-jobs-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/blindinsight/mcp/blindinsight-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/blindinsight-mcp.yml
- group: start
  href: https://artifacts.apis.io/blindinsight/sandbox/blindinsight-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/blindinsight-sandbox.yml
- group: design
  href: https://artifacts.apis.io/blindinsight/lifecycle/blindinsight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/blindinsight-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/blindinsight/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/blindinsight/llms/blindinsight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blindinsight-llms.txt
- group: company
  title: ''
  type: Website
  url: https://blindinsight.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.blindinsight.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blindinsight.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.blindinsight.io/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blindinsight.io/getting-started/
- group: start
  title: ''
  type: SignUp
  url: https://app.blindinsight.io/
- group: start
  title: ''
  type: Login
  url: https://app.blindinsight.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blind-insight
created: '2026-07-17'
description: BlindInsight (Blind Insight) is an end-to-end encrypted datastore and privacy-preserving data-analysis platform. It lets teams encrypt, ingest, search, and run machine learning and LLM queries over fully encrypted records without ever exposing plaintext, using a locally deployed Blind Proxy that transparently performs client-side encryption and decryption against the cloud REST API. The platform provides schema-constrained encrypted fields, searchable encryption, key sharing and keyring management, role- and team-based access grants, organization and user management, resumable batch ingestion, and a BlindLLM interface for prompting models over protected data — aimed at regulated, compliance-sensitive workloads.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blindinsight.png
layout: provider
modified: '2026-07-18'
name: BlindInsight
nav: Providers
network: true
overview: 'BlindInsight publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Accounts API, Blindllm API, Blindllm Queries API, and 16 more. Tagged areas include Company, Security, Encryption, Privacy, and Confidential Computing.


  The BlindInsight catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  BlindInsight''s developer surface includes authentication, CLI, sandbox, documentation, API reference, getting-started guide, signup flow, and 18 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: BlindInsight API Rules
  rule_count: 47
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 11
  slug: blindinsight-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blindinsight/blindinsight-2026-07-25T203316.png
security:
- kind: authentication
  name: BlindInsight Authentication
  slug: blindinsight-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: BlindInsight Domain Security
  slug: blindinsight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Ingest encrypted records into Blind Insight
  slug: blindinsight-ingest-encrypted-records
  url: https://artifacts.apis.io/blindinsight/skills/blindinsight-ingest-encrypted-records.md
- name: Search and decrypt Blind Insight records
  slug: blindinsight-search-encrypted-data
  url: https://artifacts.apis.io/blindinsight/skills/blindinsight-search-encrypted-data.md
- name: Share keys and grant access in Blind Insight
  slug: blindinsight-share-keys-and-grant-access
  url: https://artifacts.apis.io/blindinsight/skills/blindinsight-share-keys-and-grant-access.md
slug: blindinsight
tags:
- Company
- Security
- Encryption
- Privacy
- Confidential Computing
- Data
- Machine Learning
- Compliance
- Cryptography
- Real-Time
website: https://blindinsight.io
---
