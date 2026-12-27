---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Opsian Agentic Access
  operation_count: 12
  slug: opsian-io-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, no sign-in, no key) whose tools read Opsian's published record and, with the person's consent, send a message or request a call; a server card is
  name: Opsian MCP Server
  slug: opsian-mcp-server
- baseURL: https://opsian.io/api/v1
  baseurl_source: declared
  description: What Opsian Group is and what its companies do.
  name: Opsian Company API
  slug: opsian-io-company-api
- baseURL: https://opsian.io/api/v1
  baseurl_source: declared
  description: Reach Opsian's team for a person who asks.
  name: Opsian Enquiries API
  slug: opsian-io-enquiries-api
- baseURL: https://opsian.io/api/v1
  baseurl_source: declared
  description: What Opsian has built and written.
  name: Opsian Work API
  slug: opsian-io-work-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/opsian-io/agentic-access/opsian-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opsian-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/opsian-io/rate-limits/opsian-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opsian-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opsian-io/plans/opsian-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opsian-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opsian-io/rules/opsian-io-rules.yml
  title: ''
  type: Spectral
  url: rules/opsian-io-rules.yml
- group: design
  href: https://artifacts.apis.io/opsian-io/json-ld/opsian-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opsian-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/opsian-io/vocabulary/opsian-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opsian-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opsian-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opsian-io/data-model/opsian-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opsian-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/opsian-io/conventions/opsian-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/opsian-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/opsian-io/conventions/opsian-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opsian-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/opsian-io/sandbox/opsian-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/opsian-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/opsian-io/security/opsian-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/opsian-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opsian-io/authentication/opsian-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opsian-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://opsian.io/developers
- group: design
  href: https://artifacts.apis.io/opsian-io/lifecycle/opsian-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opsian-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opsian-io/errors/opsian-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opsian-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opsian-io/conformance/opsian-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opsian-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opsian-io/llms/opsian-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opsian-io-llms.txt
- group: build
  href: https://artifacts.apis.io/opsian-io/mcp/opsian-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/opsian-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/opsian-io/mcp/opsian-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opsian-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/opsian-io/well-known/opsian-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/opsian-io-security.txt
- group: agent
  href: https://artifacts.apis.io/opsian-io/well-known/opsian-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opsian-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/opsian-io/hosts/opsian-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opsian-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/opsian-io/integrations/opsian-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opsian-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opsian-io/vendors/opsian-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opsian-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opsian-io/security/opsian-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/opsian-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/opsian-io/security/opsian-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opsian-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opsian.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opsian.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://opsian.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://opsian.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://opsian.io/developers
- group: operate
  title: ''
  type: Support
  url: https://opsian.io/contact
- group: company
  title: ''
  type: Blog
  url: https://opsian.io/newsroom
- group: company
  title: ''
  type: Newsroom
  url: https://opsian.io/newsroom
- group: company
  title: ''
  type: Careers
  url: https://opsian.io/careers
- group: company
  title: ''
  type: Investors
  url: https://opsian.io/investors
- group: company
  title: ''
  type: Partners
  url: https://opsian.io/newsroom/partners
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opsian.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opsian.io/legal/privacy
- group: other
  title: ''
  type: APICatalog
  url: https://opsian.io/.well-known/api-catalog
- group: other
  title: ''
  type: HealthCheck
  url: https://opsian.io/api/health
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opsian.io/legal/privacy
created: '2026-12-25'
description: Opsian Group is a US diversified group presented at opsian.io; its technology company, Opsian Technologies LLC, designs, builds and supports AI systems and custom software for organisations in defence, healthcare, hospitality, manufacturing, logistics, finance and retail, and its hospitality company, RQ | Opsian Hotels, manages hotel properties. Opsian publishes an open, keyless public JSON API and a remote Streamable HTTP MCP server that expose its published company record (services, industries, engagement process, case studies, insights, open roles, search) and let an agent send a message or request a call on behalf of a consenting person, with a sandbox, OpenAPI 3.1 description, llms.txt, agent skills and an RFC 9727 API catalog.
image: https://opsian.io/icon.png
jsonld:
- class_count: 1
  name: Opsian Io Context
  property_count: 6
  slug: opsian-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at opsian.io over streamable HTTP; 12 tools listed.
  name: Opsian MCP server
  slug: io-opsian-opsian
modified: '2026-12-25'
name: Opsian
nav: Providers
network: true
overview: 'Opsian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Company API, Enquiries API, Work API, and 1 more. Tagged areas include Company, Artificial Intelligence, Custom Software, Consulting, and Hospitality.


  The Opsian catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Opsian''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 36 more developer resources.'
plans:
- name: Opsian Plans Pricing
  plan_count: 1
  slug: opsian-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Opsian Rate Limits
  slug: opsian-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Opsian API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: opsian-io-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Opsian Authentication
  slug: opsian-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Opsian Domain Security
  slug: opsian-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Opsian Vulnerability Disclosure
  slug: opsian-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: opsian-company-record
  slug: opsian-io-company-record
  url: https://artifacts.apis.io/opsian-io/skills/opsian-io-company-record.md
- name: opsian-contact-and-audit
  slug: opsian-io-contact-and-audit
  url: https://artifacts.apis.io/opsian-io/skills/opsian-io-contact-and-audit.md
- name: opsian-describe-project
  slug: opsian-io-describe-project
  url: https://artifacts.apis.io/opsian-io/skills/opsian-io-describe-project.md
- name: opsian-request-call
  slug: opsian-io-request-call
  url: https://artifacts.apis.io/opsian-io/skills/opsian-io-request-call.md
slug: opsian-io
tags:
- Company
- Artificial Intelligence
- Custom Software
- Consulting
- Hospitality
- MCP
- OpenAPI
website: https://opsian.io/
---
