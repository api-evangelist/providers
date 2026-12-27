---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 3
  name: Tinfoil Agentic Access
  operation_count: 89
  slug: tinfoil-agentic-access
  summary_line: 89 operations · 45 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: OpenAI-compatible inference endpoint (chat completions and responses, embeddings, audio, document processing, web search and privacy filter) serving open-source models inside attested secure enclaves.
  name: Tinfoil Inference API
  slug: tinfoil-inference-api
- description: Remote MCP server (Streamable HTTP) running inside a Tinfoil secure enclave that exposes search (Exa index) and fetch (live page text via Context.dev) tools, with optional PII masking of outgoing quer
  name: Tinfoil Confidential Web Search MCP Server
  slug: tinfoil-websearch-mcp
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: SSH public keys for attested SSH access to containers, custom domains that route to containers, and credentials for pulling images from private registries. An organization can store one ecr and one cu
  name: Tinfoil Access API
  slug: tinfoil-access-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: The identity and organization behind the API key, and the token usage and invoices of the personal account or organization.
  name: Tinfoil Account API
  slug: tinfoil-account-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Inference API keys of the personal account or organization.
  name: Tinfoil API keys API
  slug: tinfoil-api-keys-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Bunker owner keys and owner attestation.
  name: Tinfoil Bunkers API
  slug: tinfoil-bunkers-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Publish tinfoil-config.yml revisions, read published configs, and resolve the endorsements that let clients verify them.
  name: Tinfoil Config registry API
  slug: tinfoil-config-registry-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Move a container to a new release, and promote or cancel an update that is held for review.
  name: Tinfoil Container updates API
  slug: tinfoil-container-updates-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Create, deploy, and stop confidential containers.
  name: Tinfoil Containers API
  slug: tinfoil-containers-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Repository config and image builds through the Tinfoil GitHub app, and packaging Hugging Face models for use in containers. Packaging models requires a GPU entitlement or model access for the organiza
  name: Tinfoil GitHub & models API
  slug: tinfoil-github-models-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Groups of containers deployed from the same config source.
  name: Tinfoil Projects API
  slug: tinfoil-projects-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Organization secrets available to containers, and secrets scoped to a single GitHub repository.
  name: Tinfoil Secrets API
  slug: tinfoil-secrets-api
- baseURL: https://api.tinfoil.sh
  baseurl_source: declared
  description: Encrypted persistent volumes that attach to containers.
  name: Tinfoil Volumes API
  slug: tinfoil-volumes-api
artifact_total: 34
common:
- group: build
  href: https://artifacts.apis.io/tinfoil/mcp/tinfoil-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tinfoil-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tinfoil/agentic-access/tinfoil-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tinfoil-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tinfoil/rate-limits/tinfoil-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tinfoil-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tinfoil/plans/tinfoil-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tinfoil-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tinfoil/rules/tinfoil-rules.yml
  title: ''
  type: Spectral
  url: rules/tinfoil-rules.yml
- group: design
  href: https://artifacts.apis.io/tinfoil/json-ld/tinfoil-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tinfoil-context.jsonld
- group: design
  href: https://artifacts.apis.io/tinfoil/vocabulary/tinfoil-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tinfoil-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tinfoil/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tinfoil/data-model/tinfoil-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tinfoil-data-model.yml
- group: design
  href: https://artifacts.apis.io/tinfoil/components/tinfoil-components.yml
  title: ''
  type: Components
  url: components/tinfoil-components.yml
- group: build
  href: https://artifacts.apis.io/tinfoil/cli/tinfoil-cli.yml
  title: ''
  type: CLI
  url: cli/tinfoil-cli.yml
- group: operate
  href: https://artifacts.apis.io/tinfoil/changelog/tinfoil-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tinfoil-changelog.yml
- group: design
  href: https://artifacts.apis.io/tinfoil/conventions/tinfoil-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tinfoil-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tinfoil.sh/
- group: auth
  href: https://artifacts.apis.io/tinfoil/security/tinfoil-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tinfoil-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.tinfoil.sh/security#report-a-vulnerability
- group: auth
  href: https://artifacts.apis.io/tinfoil/scopes/tinfoil-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tinfoil-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.tinfoil.sh/resources/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tinfoil.sh
- group: design
  href: https://artifacts.apis.io/tinfoil/lifecycle/tinfoil-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tinfoil-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tinfoil/errors/tinfoil-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tinfoil-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tinfoil/conformance/tinfoil-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tinfoil-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tinfoil/llms/tinfoil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tinfoil-llms.txt
- group: other
  href: https://artifacts.apis.io/tinfoil/a2a/tinfoil-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tinfoil-a2a.yml
- group: auth
  href: https://artifacts.apis.io/tinfoil/well-known/tinfoil-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tinfoil-security.txt
- group: agent
  href: https://artifacts.apis.io/tinfoil/well-known/tinfoil-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tinfoil-well-known.yml
- group: other
  href: https://artifacts.apis.io/tinfoil/hosts/tinfoil-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tinfoil-hosts.yml
- group: build
  href: https://artifacts.apis.io/tinfoil/integrations/tinfoil-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tinfoil-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tinfoil/vendors/tinfoil-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tinfoil-vendors.yml
- group: build
  href: https://artifacts.apis.io/tinfoil/packages/tinfoil-packages.yml
  title: ''
  type: SDKs
  url: packages/tinfoil-packages.yml
- group: build
  href: https://artifacts.apis.io/tinfoil/packages/tinfoil-packages.yml
  title: ''
  type: Packages
  url: packages/tinfoil-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tinfoil.sh/
- group: auth
  href: https://artifacts.apis.io/tinfoil/authentication/tinfoil-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tinfoil-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tinfoil/security/tinfoil-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tinfoil-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tinfoil/security/tinfoil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tinfoil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tinfoil.sh
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tinfoil.sh
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tinfoil.sh/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tinfoil.sh/quickstart
- group: company
  title: ''
  type: Blog
  url: https://tinfoil.sh/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tinfoilsh
- group: commercial
  title: ''
  type: Pricing
  url: https://tinfoil.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.tinfoil.sh/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tinfoil.sh/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tinfoil.sh/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tinfoil.sh/resources/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tinfoil.sh/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.tinfoil.sh/en/subprocessors
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://tinfoil.sh/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://tinfoil.sh/privacy
created: '2026-12-24'
description: Tinfoil, Inc. (San Francisco; Y Combinator-backed) runs a private AI cloud built so that it cannot read customers' prompts, files or responses, and so customers can verify that themselves through hardware attestation of secure enclaves. It offers Tinfoil Chat, an OpenAI-compatible Inference API serving open-source models inside attested enclaves, Tinfoil Containers for running your own Docker images in a verifiable enclave, and Bunkers, persistent sandboxes for AI agents. Developers use first-party SDKs for Python, JavaScript, Go, Rust, Swift and Kotlin that verify the enclave before any request, a CLI, a local verifying proxy, a confidential web-search MCP server, and an Admin/Controlplane API for keys, billing and container management.
image: https://tinfoil.sh/social-banner.jpg
json_schemas:
- name: APIKey
  property_count: 27
  slug: tinfoil-apikey
- name: ContainerCreateRequest
  property_count: 20
  slug: tinfoil-container-create-request
- name: Container
  property_count: 64
  slug: tinfoil-container
- name: ContainerUpdatePlan
  property_count: 16
  slug: tinfoil-container-update-plan
- name: ContainerUpdateRequest
  property_count: 13
  slug: tinfoil-container-update-request
- name: InfrastructureLimits
  property_count: 11
  slug: tinfoil-infrastructure-limits
jsonld:
- class_count: 93
  name: Tinfoil Context
  property_count: 343
  slug: tinfoil-context
layout: provider
mcp_servers:
- description: Remote MCP server at websearch.tinfoil.sh requiring an API key.
  name: Tinfoil MCP servers
  slug: tinfoil-mcp-servers
modified: '2026-12-24'
name: Tinfoil
nav: Providers
network: true
overview: 'Tinfoil publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Access API, Account API, API keys API, and 10 more. Tagged areas include Company, Artificial Intelligence, Confidential Computing, Privacy, and Inference.


  The Tinfoil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tinfoil''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 43 more developer resources.'
plans:
- name: Tinfoil Plans Pricing
  plan_count: 34
  slug: tinfoil-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Tinfoil Rate Limits
  slug: tinfoil-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Tinfoil API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 13
  slug: tinfoil-rules
scopes:
- name: Tinfoil Scopes
  scope_count: 52
  slug: tinfoil-scopes
  summary_line: 52 scopes
score:
  band: exemplar
  composite: 76.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.23
      facet: regulatory
      mean: 15.1
      score: 56.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.31
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 83.7
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tinfoil Authentication
  slug: tinfoil-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Tinfoil Domain Security
  slug: tinfoil-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tinfoil Vulnerability Disclosure
  slug: tinfoil-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tinfoil Trust Center
  slug: tinfoil-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: tinfoil-deploy-a-confidential-container
  slug: tinfoil-deploy-a-confidential-container
  url: https://artifacts.apis.io/tinfoil/skills/tinfoil-deploy-a-confidential-container.md
- name: tinfoil-manage-inference-api-keys
  slug: tinfoil-manage-inference-api-keys
  url: https://artifacts.apis.io/tinfoil/skills/tinfoil-manage-inference-api-keys.md
- name: tinfoil-read-usage-and-billing
  slug: tinfoil-read-usage-and-billing
  url: https://artifacts.apis.io/tinfoil/skills/tinfoil-read-usage-and-billing.md
- name: tinfoil-update-a-container-safely
  slug: tinfoil-update-a-container-safely
  url: https://artifacts.apis.io/tinfoil/skills/tinfoil-update-a-container-safely.md
slug: tinfoil
tags:
- Company
- Artificial Intelligence
- Confidential Computing
- Privacy
- Inference
- Secure Enclaves
- Attestation
- LLM
- Containers
- AI Agents
website: https://tinfoil.sh
---
