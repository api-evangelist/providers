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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Anara Agentic Access
  operation_count: 7
  slug: anara-agentic-access
  summary_line: 7 operations · 4 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.anara.com
  baseurl_source: declared
  description: The account API from Anara, for account.
  name: Anara Account API
  slug: anara-account-api
- baseURL: https://api.anara.com
  baseurl_source: declared
  description: The health API from Anara, for health.
  name: Anara Health API
  slug: anara-health-api
- baseURL: https://api.anara.com
  baseurl_source: declared
  description: The keys API from Anara, for keys.
  name: Anara Keys API
  slug: anara-keys-api
- baseURL: https://api.anara.com
  baseurl_source: declared
  description: The papers API from Anara, for papers.
  name: Anara Papers API
  slug: anara-papers-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/anara/agentic-access/anara-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anara-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/anara/rate-limits/anara-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anara-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anara/plans/anara-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anara-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anara/rules/anara-rules.yml
  title: ''
  type: Spectral
  url: rules/anara-rules.yml
- group: design
  href: https://artifacts.apis.io/anara/json-ld/anara-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anara-context.jsonld
- group: design
  href: https://artifacts.apis.io/anara/vocabulary/anara-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anara-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/anara/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/anara/data-model/anara-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anara-data-model.yml
- group: design
  href: https://artifacts.apis.io/anara/components/anara-components.yml
  title: ''
  type: Components
  url: components/anara-components.yml
- group: operate
  href: https://artifacts.apis.io/anara/changelog/anara-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/anara-changelog.yml
- group: design
  href: https://artifacts.apis.io/anara/conventions/anara-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anara-conventions.yml
- group: start
  href: https://artifacts.apis.io/anara/sandbox/anara-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/anara-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://anara.com/security
- group: operate
  href: https://artifacts.apis.io/anara/lifecycle/anara-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/anara-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anara/lifecycle/anara-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anara-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/anara/errors/anara-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anara-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anara/conformance/anara-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anara-conformance.yml
- group: other
  href: https://artifacts.apis.io/anara/overlays/anara-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/anara-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/anara/llms/anara-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anara-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/anara/llms/anara-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anara-llms.txt
- group: agent
  href: https://artifacts.apis.io/anara/llms/anara-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anara-api-llms.txt
- group: build
  href: https://artifacts.apis.io/anara/mcp/anara-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/anara-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/anara/mcp/anara-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anara-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anara/well-known/anara-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anara-support-security.txt
- group: agent
  href: https://artifacts.apis.io/anara/well-known/anara-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anara-well-known.yml
- group: other
  href: https://artifacts.apis.io/anara/hosts/anara-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anara-hosts.yml
- group: build
  href: https://artifacts.apis.io/anara/integrations/anara-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anara-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anara/vendors/anara-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anara-vendors.yml
- group: build
  href: https://artifacts.apis.io/anara/packages/anara-packages.yml
  title: ''
  type: SDKs
  url: packages/anara-packages.yml
- group: build
  href: https://artifacts.apis.io/anara/packages/anara-packages.yml
  title: ''
  type: Packages
  url: packages/anara-packages.yml
- group: auth
  href: https://artifacts.apis.io/anara/authentication/anara-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anara-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://anara.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.anara.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anara.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.anara.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.anara.com/guides/quickstart
- group: start
  title: ''
  type: Sandbox
  url: https://platform.anara.com/playground
- group: operate
  title: ''
  type: Support
  url: https://support.anara.com
- group: company
  title: ''
  type: Blog
  url: https://anara.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://anara.com/updates
- group: commercial
  title: ''
  type: Pricing
  url: https://anara.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://anara.com/login
- group: start
  title: ''
  type: Login
  url: https://anara.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.anara.com
- group: auth
  title: ''
  type: Security
  url: https://anara.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anara.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anara.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://anara.com/contact-sales
- group: operate
  title: ''
  type: FAQ
  url: https://anara.com/faqs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anaralabs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/anara
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anaralabs/
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/7c9ucr3DZJ
- group: auth
  href: https://artifacts.apis.io/anara/security/anara-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anara-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anara/security/anara-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anara-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anara/security/anara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anara-domain-security.yml
created: '2026-12-09'
description: Anara (Anara Labs, Inc., backed by Y Combinator) builds an AI research assistant for science that searches the academic literature, answers questions across a personal library of papers and files, and writes with verifiable source citations. It offers a Workspace API documented at docs.anara.com, a developer platform and playground, MCP access to Anara, connectors for Zotero, Mendeley, Google Drive and Notion, and apps for Mac, iPhone, Microsoft Word and Chrome.
image: https://static.anara.com/images/og-main-anara-v2.png?v=57b8f504ea1c
jsonld:
- class_count: 7
  name: Anara Context
  property_count: 6
  slug: anara-context
layout: provider
mcp_servers:
- description: Anara's official remote MCP server, which lets another AI assistant work with an Anara research workspace library and start research runs. It is advertised in the server card at https://anara.com/.wel
  name: Anara MCP Server
  slug: anara-mcp-server
modified: '2026-12-09'
name: Anara
nav: Providers
network: true
overview: 'Anara publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Health API, Keys API, and 1 more. Tagged areas include Company, Artificial Intelligence, Research, Academic Literature, and Citations.


  The Anara catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Anara''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 49 more developer resources.'
plans:
- name: Anara Plans Pricing
  plan_count: 4
  slug: anara-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Anara Rate Limits
  slug: anara-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Anara API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 1
  slug: anara-rules
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 18.4
      score: 34.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.36
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Anara Authentication
  slug: anara-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Anara Domain Security
  slug: anara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anara Vulnerability Disclosure
  slug: anara-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Anara Trust Center
  slug: anara-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: anara-manage-key-and-balance
  slug: anara-manage-key-and-balance
  url: https://artifacts.apis.io/anara/skills/anara-manage-key-and-balance.md
- name: anara-resolve-papers
  slug: anara-resolve-papers
  url: https://artifacts.apis.io/anara/skills/anara-resolve-papers.md
- name: anara-search-papers
  slug: anara-search-papers
  url: https://artifacts.apis.io/anara/skills/anara-search-papers.md
slug: anara
tags:
- Company
- Artificial Intelligence
- Research
- Academic Literature
- Citations
- Science
- Knowledge Management
- MCP
website: https://anara.com
---
