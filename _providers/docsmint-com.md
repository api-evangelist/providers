---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: docsmint-com Agentic Access
  operation_count: 82
  slug: docsmint-com-agentic-access
  summary_line: 82 operations · 44 acting
api_count: 1
apis:
- description: Self-hosted AI-native knowledge workspace API.
  name: DocsMint API
  slug: docsmint-api
- description: Operator maintenance endpoints (reindex, embedding stats, provider health) — API key protected
  name: docsmint-com Admin API
  slug: docsmint-com-admin-api
- description: The Attachments API from docsmint-com — 3 operation(s) for attachments.
  name: docsmint-com Attachments API
  slug: docsmint-com-attachments-api
- description: Authentication endpoints
  name: docsmint-com Auth API
  slug: docsmint-com-auth-api
- description: Category management for folders and documents
  name: docsmint-com Categories API
  slug: docsmint-com-categories-api
- description: The Csrf Token API from docsmint-com — 1 operation(s) for csrf token.
  name: docsmint-com Csrf Token API
  slug: docsmint-com-csrf-token-api
- description: Document CRUD and search
  name: docsmint-com Documents API
  slug: docsmint-com-documents-api
- description: Folder management
  name: docsmint-com Folders API
  slug: docsmint-com-folders-api
- description: GraphRAG entity and relationship queries (AGE)
  name: docsmint-com Graph API
  slug: docsmint-com-graph-api
- description: The Health API from docsmint-com — 1 operation(s) for health.
  name: docsmint-com Health API
  slug: docsmint-com-health-api
- description: The Keys API from docsmint-com — 4 operation(s) for keys.
  name: docsmint-com Keys API
  slug: docsmint-com-keys-api
- description: The Plugins API from docsmint-com — 2 operation(s) for plugins.
  name: docsmint-com Plugins API
  slug: docsmint-com-plugins-api
- description: Hybrid full-text + semantic search
  name: docsmint-com Search API
  slug: docsmint-com-search-api
- description: Sharing and guest access
  name: docsmint-com Share API
  slug: docsmint-com-share-api
- description: Tag management
  name: docsmint-com Tags API
  slug: docsmint-com-tags-api
- description: The Trash API from docsmint-com — 3 operation(s) for trash.
  name: docsmint-com Trash API
  slug: docsmint-com-trash-api
- description: The Webhooks API from docsmint-com — 1 operation(s) for webhooks.
  name: docsmint-com Webhooks API
  slug: docsmint-com-webhooks-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/docsmint-com/capabilities/docsmint-com-capability-edges.yml
  title: docsmint-com Business Capability Map
  type: CapabilityMap
  url: capabilities/docsmint-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/docsmint-com/agentic-access/docsmint-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docsmint-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/docsmint-com/plans/docsmint-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docsmint-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docsmint-com/rules/docsmint-com-rules.yml
  title: ''
  type: Spectral
  url: rules/docsmint-com-rules.yml
- group: design
  href: https://artifacts.apis.io/docsmint-com/json-ld/docsmint-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docsmint-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/docsmint-com/vocabulary/docsmint-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docsmint-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docsmint-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docsmint-com/data-model/docsmint-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docsmint-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/docsmint-com/changelog/docsmint-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/docsmint-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/docsmint-com/authentication/docsmint-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docsmint-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/docsmint-com/errors/docsmint-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docsmint-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docsmint-com/conformance/docsmint-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docsmint-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docsmint-com/llms/docsmint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docsmint-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/docsmint-com/mcp/docsmint-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docsmint-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/docsmint-com/well-known/docsmint-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docsmint-com-security.txt
- group: agent
  href: https://artifacts.apis.io/docsmint-com/well-known/docsmint-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docsmint-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/docsmint-com/hosts/docsmint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docsmint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/docsmint-com/vendors/docsmint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docsmint-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/docsmint-com/packages/docsmint-com-packages.yml
  title: ''
  type: SDKs
  url: packages/docsmint-com-packages.yml
- group: build
  href: https://artifacts.apis.io/docsmint-com/packages/docsmint-com-packages.yml
  title: ''
  type: Packages
  url: packages/docsmint-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://docsmint.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://docsmint.com/releases
- group: auth
  href: https://artifacts.apis.io/docsmint-com/security/docsmint-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docsmint-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docsmint-com/security/docsmint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docsmint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docsmint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docsmint.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docsmint.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docsmint.com/#features
- group: operate
  title: ''
  type: Support
  url: https://docsmint.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://docsmint.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://docsmint.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docsmint.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docsmint.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HiAi-gg
- group: commercial
  href: https://artifacts.apis.io/docsmint-com/terms/docsmint-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docsmint-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docsmint-com/privacy/docsmint-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docsmint-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docsmint-com/eligibility/docsmint-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docsmint-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docsmint-com/ai-preferences/docsmint-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docsmint-com-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://docsmint.com/mcp
  - status: 200
    url: https://docsmint.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: DocsMint provides a SaaS platform that lets teams create, edit, and organize documents while leveraging AI-powered search and assistance. Users can store knowledge, collaborate in real time, and integrate the workspace with AI tools for content generation, summarization, and retrieval, all within a secure, cloud‑based environment.
finops:
- has_sources: true
  method: derived
  name: docsmint-com Finops
  primary_unit: subscription
  service_category: ''
  slug: docsmint-com-finops
  template: false
image: https://docsmint.com/apple-touch-icon.png
jsonld:
- class_count: 11
  name: Docsmint Com Context
  property_count: 39
  slug: docsmint-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docsmint.com.
  name: docsmint-com MCP Server
  slug: docsmint-com-mcp-yml
modified: '2026-10-30'
name: docsmint-com
nav: Providers
network: true
overview: 'docsmint-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Admin API, Attachments API, Auth API, and 14 more. Tagged areas include Artificial Intelligence, Document Management, Knowledge Base, Software-as-a-Service, and Collaboration.


  The docsmint-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  docsmint-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 31 more developer resources.'
plans:
- name: docsmint-com Plans Pricing
  plan_count: 3
  slug: docsmint-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: docsmint-com Rate Limits
  slug: docsmint-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: docsmint-com API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: docsmint-com-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.78
  coverage:
    artifact_dirs: 40
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 51.0
    developer_ergonomics: 51.6
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/docsmint-com/docsmint-com-2026-11-03T130857.png
security:
- kind: authentication
  name: docsmint-com Authentication
  slug: docsmint-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: docsmint-com Domain Security
  slug: docsmint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: docsmint-com Vulnerability Disclosure
  slug: docsmint-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: docsmint-com
tags:
- Artificial Intelligence
- Document Management
- Knowledge Base
- Software-as-a-Service
- Collaboration
website: https://docsmint.com/
---
