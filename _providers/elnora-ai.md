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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 3
  name: Elnora AI Agentic Access
  operation_count: 125
  slug: elnora-ai-agentic-access
  summary_line: 125 operations · 72 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Account API from Elnora AI — 10 operation(s) for account.
  name: Elnora AI Account API
  slug: elnora-ai-account-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Audit API from Elnora AI — 1 operation(s) for audit.
  name: Elnora AI Audit API
  slug: elnora-ai-audit-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The ConnectionsOAuth API from Elnora AI — 3 operation(s) for connectionsoauth.
  name: Elnora AI Connections O Auth API
  slug: elnora-ai-connectionsoauth-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Feedback API from Elnora AI — 1 operation(s) for feedback.
  name: Elnora AI Feedback API
  slug: elnora-ai-feedback-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Files API from Elnora AI — 24 operation(s) for files.
  name: Elnora AI Files API
  slug: elnora-ai-files-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Folders API from Elnora AI — 23 operation(s) for folders.
  name: Elnora AI Folders API
  slug: elnora-ai-folders-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The McpConnections API from Elnora AI — 9 operation(s) for mcpconnections.
  name: Elnora AI MCP Connections API
  slug: elnora-ai-mcpconnections-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Organization API from Elnora AI — 13 operation(s) for organization.
  name: Elnora AI Organization API
  slug: elnora-ai-organization-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The OrganizationInvitation API from Elnora AI — 3 operation(s) for organizationinvitation.
  name: Elnora AI Organization Invitation API
  slug: elnora-ai-organizationinvitation-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The OrganizationLibrary API from Elnora AI — 3 operation(s) for organizationlibrary.
  name: Elnora AI Organization Library API
  slug: elnora-ai-organizationlibrary-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The PublicInvitation API from Elnora AI — 2 operation(s) for publicinvitation.
  name: Elnora AI Public Invitation API
  slug: elnora-ai-publicinvitation-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Search API from Elnora AI — 4 operation(s) for search.
  name: Elnora AI Search API
  slug: elnora-ai-search-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Tasks API from Elnora AI — 8 operation(s) for tasks.
  name: Elnora AI Tasks API
  slug: elnora-ai-tasks-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The Version API from Elnora AI — 1 operation(s) for version.
  name: Elnora AI Version API
  slug: elnora-ai-version-api
- baseURL: https://platform.elnora.ai/api/v1
  baseurl_source: declared
  description: The API Key API from Elnora AI — 3 operation(s) for api key.
  name: Elnora AI API Key API
  slug: elnora-ai-api-key-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/elnora-ai/capabilities/elnora-ai-capability-edges.yml
  title: Elnora AI Business Capability Map
  type: CapabilityMap
  url: capabilities/elnora-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/elnora-ai/agentic-access/elnora-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elnora-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/elnora-ai/rules/elnora-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/elnora-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/elnora-ai/json-ld/elnora-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elnora-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/elnora-ai/vocabulary/elnora-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elnora-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/elnora-ai/data-model/elnora-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elnora-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/elnora-ai/cli/elnora-ai-cli.yml
  title: ''
  type: CLI
  url: cli/elnora-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/elnora-ai/conventions/elnora-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elnora-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://elnora.ai/security
- group: auth
  href: https://artifacts.apis.io/elnora-ai/authentication/elnora-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elnora-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/elnora-ai/errors/elnora-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elnora-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elnora-ai/conformance/elnora-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elnora-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elnora-ai/llms/elnora-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elnora-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/elnora-ai/well-known/elnora-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elnora-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/elnora-ai/well-known/elnora-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/elnora-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/elnora-ai/well-known/elnora-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elnora-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/elnora-ai/hosts/elnora-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elnora-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/elnora-ai/vendors/elnora-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elnora-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/elnora-ai/packages/elnora-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/elnora-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/elnora-ai/packages/elnora-ai-packages.yml
  title: ''
  type: Packages
  url: packages/elnora-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elnora.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://elnora.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elnora.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://elnora.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://elnora.ai/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Elnora-AI
- group: operate
  title: ''
  type: ChangeLog
  url: https://elnora.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://elnora.ai/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.elnora.ai\\\
- group: auth
  href: https://artifacts.apis.io/elnora-ai/security/elnora-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elnora-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elnora-ai/security/elnora-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elnora-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elnora-ai/security/elnora-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elnora-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elnora.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elnora.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.elnora.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.elnora.ai/docs/get-started
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-websearch-tools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-ai-agent-hackathon-starter-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-merit-aktiva
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-linear
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/knowledge-vault
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-google-workspace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-slack
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-whatsapp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-vanta
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-luma
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/elnora-ai/elnora-travel
created: '2026-11-06'
description: Elnora AI is an artificial intelligence agent designed to accelerate laboratory work. It plans experiments, writes and optimises lab protocols, searches scientific literature and databases, analyses results, and remembers how a lab operates, helping teams discover faster within their existing tools and workflows.
image: https://elnora.ai/og-image.jpg
jsonld:
- class_count: 99
  name: Elnora Ai Context
  property_count: 235
  slug: elnora-ai-context
layout: provider
modified: '2026-11-06'
name: Elnora AI
nav: Providers
network: true
overview: 'Elnora AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Audit API, Connections O Auth API, and 12 more. Tagged areas include AI Agents, Lab Automation, Life Sciences, Pharma, and CRO.


  The Elnora AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Elnora AI''s developer surface includes CLI, authentication, pricing, changelog, engineering blog, documentation, API reference, and 42 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Elnora AI API Rules
  rule_count: 44
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 9
  slug: elnora-ai-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 12.1
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 69.1
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Elnora AI Authentication
  slug: elnora-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Elnora AI Domain Security
  slug: elnora-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Elnora AI Vulnerability Disclosure
  slug: elnora-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Elnora AI Trust Center
  slug: elnora-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: elnora-ai
tags:
- AI Agents
- Lab Automation
- Life Sciences
- Pharma
- CRO
- Research Tools
website: https://elnora.ai/
---
