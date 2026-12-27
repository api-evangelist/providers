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
    cli: quarter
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
  score: 6.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful management API for the CTERA Portal. Exposes a uniform object namespace (users, devices, folders, and more) where each object is addressed by a unique URI, using GET/PUT/POST/DELETE verbs. Aut
  name: CTERA Portal RESTful API
  slug: ctera-portal-restful-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.ctera.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ctera.com/help/portal/6.0/api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.ctera.com/help/portal/6.0/api/CTERA%20Portal%20APIs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ctera.com/help/portal/6.0/api/CTERA%20Portal%20APIs/CTERA_Portal_API_Developer_Guide2.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://kb.ctera.com/
- group: operate
  title: ''
  type: Support
  url: https://www.ctera.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.ctera.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ctera
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ctera.com/eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ctera.com/privacy-policy/
- group: learn
  title: ''
  type: Training
  url: https://www.ctera.com/ctera-training/
- group: build
  href: https://artifacts.apis.io/ctera/packages/ctera-packages.yml
  title: ''
  type: Packages
  url: packages/ctera-packages.yml
- group: build
  href: https://artifacts.apis.io/ctera/packages/ctera-packages.yml
  title: ''
  type: SDKs
  url: packages/ctera-packages.yml
- group: build
  href: https://artifacts.apis.io/ctera/cli/ctera-cli.yml
  title: ''
  type: CLI
  url: cli/ctera-cli.yml
- group: agent
  href: https://artifacts.apis.io/ctera/mcp/ctera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ctera-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ctera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ctera/llms/ctera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctera-llms.txt
- group: auth
  href: https://artifacts.apis.io/ctera/authentication/ctera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ctera-authentication.yml
- group: design
  href: https://artifacts.apis.io/ctera/conventions/ctera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ctera-conventions.yml
- group: design
  href: https://artifacts.apis.io/ctera/errors/ctera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ctera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ctera/lifecycle/ctera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ctera-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ctera/changelog/ctera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ctera-changelog.yml
- group: design
  href: https://artifacts.apis.io/ctera/conformance/ctera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ctera-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ctera/security/ctera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctera-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ctera/terms/ctera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ctera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ctera/privacy/ctera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ctera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ctera/eligibility/ctera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ctera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ctera/ai-preferences/ctera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ctera-ai-preferences.yml
created: '2026-07-17'
description: CTERA operates the CTERA Intelligent Data Platform, a unified edge-to-cloud global file system and data fabric for managing unstructured file data across distributed enterprises. The platform combines secure file collaboration, cyber protection and ransomware defense, global file locking, enterprise search, data classification, and AI-readiness (InsightAI) over a single global namespace spanning edge, data center, and public cloud. CTERA is programmable through a RESTful Portal management API (uniform object namespace addressed by URIs), an official Apache-2.0 Python SDK (cterasdk), a CLI toolbox (ctools), and two official Model Context Protocol servers (mcp-ctera-core and mcp-ctera-edge) that give AI agents file-and-folder operations over the Portal and Edge Filer. CTERA was surfaced as a portfolio company of Bessemer Venture Partners.
image: https://www.ctera.com/wp-content/uploads/2021/03/ctera-logo.png
layout: provider
mcp_servers:
- description: 'CTERA publishes two official, open-source (Apache-2.0) Model Context Protocol servers that give AI agents file-and-folder management over the CTERA Intelligent Data Platform: one for the CTERA Portal '
  name: CTERA MCP Server
  slug: ctera-mcp-yml
modified: '2026-07-18'
name: CTERA
nav: Providers
network: true
overview: 'CTERA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Storage, File Storage, and Global File System.


  CTERA''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, training material, CLI, and 21 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 29.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 30.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ctera/ctera-2026-07-25T210844.png
security:
- kind: authentication
  name: CTERA Authentication
  slug: ctera-authentication
  summary_line: session-cookie · 1 scheme
- kind: domain-security
  name: CTERA Domain Security
  slug: ctera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Perform file operations on a CTERA Edge Filer
  slug: ctera-edge-file-operations
  url: https://artifacts.apis.io/ctera/skills/ctera-edge-file-operations.md
- name: Manage and share files in the CTERA Portal
  slug: ctera-portal-file-management
  url: https://artifacts.apis.io/ctera/skills/ctera-portal-file-management.md
slug: ctera
tags:
- Company
- Cloud
- Storage
- File Storage
- Global File System
- Data Management
- Edge Computing
- Cyber Protection
- Hybrid Cloud
- Unstructured Data
website: https://www.ctera.com/
---
