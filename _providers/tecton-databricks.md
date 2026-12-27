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
  - '{''url'': ''https://www.tecton.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.databricks.com/ — a different registrable domain (tecton.ai -> databricks.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: half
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
    mcp_server: documented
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
  score: 10.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the Tecton feature platform - the Feature Service (low-latency online feature retrieval, e.g. POST /api/v1/feature-service/get-features), the Ingest API, the Metadata API, and SCIM 2.0 pr
  name: Tecton HTTP API
  slug: tecton-http-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.tecton.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tecton.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tecton.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tecton.ai/http-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tecton.ai/docs/tutorials/tecton-quick-start
- group: company
  title: ''
  type: Blog
  url: https://www.tecton.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tecton-ai
- group: operate
  title: ''
  type: Support
  url: https://support.tecton.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tecton.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tecton.ai/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tecton.ai/whats-new/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.tecton.ai/docs/security
- group: build
  href: https://artifacts.apis.io/tecton-databricks/packages/tecton-databricks-packages.yml
  title: ''
  type: Packages
  url: packages/tecton-databricks-packages.yml
- group: build
  href: https://artifacts.apis.io/tecton-databricks/packages/tecton-databricks-packages.yml
  title: ''
  type: SDKs
  url: packages/tecton-databricks-packages.yml
- group: build
  href: https://artifacts.apis.io/tecton-databricks/cli/tecton-databricks-cli.yml
  title: ''
  type: CLI
  url: cli/tecton-databricks-cli.yml
- group: agent
  href: https://artifacts.apis.io/tecton-databricks/mcp/tecton-databricks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tecton-databricks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tecton-databricks/llms/tecton-databricks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tecton-databricks-llms.txt
- group: auth
  href: https://artifacts.apis.io/tecton-databricks/authentication/tecton-databricks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tecton-databricks-authentication.yml
- group: design
  href: https://artifacts.apis.io/tecton-databricks/conventions/tecton-databricks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tecton-databricks-conventions.yml
- group: design
  href: https://artifacts.apis.io/tecton-databricks/errors/tecton-databricks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tecton-databricks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tecton-databricks/lifecycle/tecton-databricks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tecton-databricks-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tecton-databricks/changelog/tecton-databricks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tecton-databricks-changelog.yml
- group: design
  href: https://artifacts.apis.io/tecton-databricks/conformance/tecton-databricks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tecton-databricks-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tecton-databricks/security/tecton-databricks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tecton-databricks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tecton-databricks/security/tecton-databricks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tecton-databricks-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tecton-databricks/terms/tecton-databricks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tecton-databricks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tecton-databricks/privacy/tecton-databricks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tecton-databricks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tecton-databricks/compliance/tecton-databricks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tecton-databricks-compliance.yml
- group: other
  href: https://artifacts.apis.io/tecton-databricks/eligibility/tecton-databricks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tecton-databricks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tecton-databricks/ai-preferences/tecton-databricks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tecton-databricks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tecton-databricks/data-license/tecton-databricks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tecton-databricks-data-license.yml
created: '2026-07-17'
description: 'Tecton is a feature platform (feature store) for machine learning and AI. It lets data and ML teams define feature transformations once and run them across batch, streaming, and real-time data sources, then materialize and serve those features from a low-latency online store. Features are authored in Python and managed GitOps-style via the tecton CLI and SDK, and consumed at inference time over the Feature Service HTTP API (Authorization: Tecton-key, or Service-Account OAuth). Tecton also ships an Ingest API, a Metadata API, an official MCP server, and Java/Python clients. The company was acquired by Databricks in August 2025 and its platform now powers real-time features and context serving for AI agents.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tecton-databricks.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 5 tools listed.
  name: Tecton (Databricks) MCP Server
  slug: tecton-mcp
modified: '2026-07-21'
name: Tecton (Databricks)
nav: Providers
network: true
overview: 'Tecton (Databricks) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Infrastructure, Feature Store, Feature Platform, and Machine Learning.


  Tecton (Databricks)''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, CLI, and 24 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 36.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 37.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tecton-databricks/tecton-databricks-2026-09-02T162713.png
security:
- kind: authentication
  name: Tecton (Databricks) Authentication
  slug: tecton-databricks-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Tecton (Databricks) Domain Security
  slug: tecton-databricks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tecton (Databricks) Trust Center
  slug: tecton-databricks-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: tecton-databricks
tags:
- Company
- AI Infrastructure
- Feature Store
- Feature Platform
- Machine Learning
- MLOps
- Real-Time
- Databricks
website: https://www.tecton.ai/
---
