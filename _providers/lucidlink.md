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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The self-hosted administrative REST API for the new LucidLink platform, delivered as the lucidlink/lucidlink-api Docker image and run on customer infrastructure so that LucidLink's zero-knowledge mode
  name: LucidLink Management API
  slug: lucidlink-management-api
- description: The LucidLink-hosted workspace web service used by the LucidLink apps and by the admin tool surface of the official LucidLink MCP server. Exposes service accounts, workspaces, members, groups, filespa
  name: LucidLink Web Service API v2
  slug: lucidlink-web-service-api-v2
- baseURL: https://api.lucidlink.com/api/v1
  baseurl_source: declared
  description: Billing operations.
  name: LucidLink Billing API
  phrasing_intents:
  - id: setPaymentDetails
    intent: Update my payment details
    question: How do I add a new card for billing?
  - id: getPaymentDetails
    intent: Get my payment details
    question: Which card is on file for billing?
  - id: getCurrentPeriod
    intent: Get the current billing period
    question: What is the current billing period?
  - id: getInvoices
    intent: List my invoices
    question: Which invoices have been issued?
  - id: getInvoiceBreakdownPerFilespace
    intent: Break down an invoice by filespace
    question: How much did each filespace cost on an invoice?
  phrasing_ops: 5
  slug: lucidlink-billing-api
- baseURL: https://api.lucidlink.com/api/v1
  baseurl_source: declared
  description: Domain operations.
  name: LucidLink Domain API
  phrasing_intents:
  - id: createDomain
    intent: Create a LucidLink domain
    question: How do I create a new LucidLink domain?
  - id: getDomains
    intent: List LucidLink domains
    question: Which LucidLink domains do I have?
  - id: getDomain
    intent: Retrieve a LucidLink domain
    question: How do I look up one LucidLink domain?
  - id: deleteDomain
    intent: Delete a LucidLink domain
    question: How do I delete a LucidLink domain?
  - id: updateDomain
    intent: Rename a LucidLink domain
    question: Can I rename an existing LucidLink domain?
  phrasing_ops: 5
  slug: lucidlink-domain-api
- baseURL: https://api.lucidlink.com/api/v1
  baseurl_source: declared
  description: Filespace operations.
  name: LucidLink Filespace API
  phrasing_intents:
  - id: createFilespace
    intent: Create a filespace
    question: How do I create a new filespace in a domain?
  - id: getFilespaces
    intent: List filespaces
    question: Which filespaces exist in my domain?
  - id: getFilespace
    intent: Get a filespace
    question: What are the details of one filespace?
  - id: deleteFilespace
    intent: Delete a filespace
    question: How do I delete a filespace?
  phrasing_ops: 4
  slug: lucidlink-filespace-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/lucidlink/capabilities/lucidlink-capability-edges.yml
  title: LucidLink Business Capability Map
  type: CapabilityMap
  url: capabilities/lucidlink-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lucidlink/overlays/lucidlink-service-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lucidlink-service-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/lucidlink/security/lucidlink-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lucidlink-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lucidlink/scopes/lucidlink-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lucidlink-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.lucidlink.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lucidlink.com/developer-platform
- group: docs
  title: ''
  type: Documentation
  url: https://support.lucidlink.com/hc/en-us/sections/45107391668493-LucidLink-Developer-Platform
- group: docs
  title: ''
  type: APIReference
  url: https://api.lucidlink.com/docs/api/v1/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.lucidlink.com/hc/en-us/articles/40221700126605-Deployment-Usage-LucidLink-API-Container
- group: operate
  title: ''
  type: Support
  url: https://support.lucidlink.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.lucidlink.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LucidLink
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lucidlink.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.lucidlink.com/register
- group: start
  title: ''
  type: Login
  url: https://app.lucidlink.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lucidlink.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lucidlink.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lucidlink.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lucidlink.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lucidlink.com/hc/en-us/sections/31125638256269-Release-notes
- group: commercial
  href: https://artifacts.apis.io/lucidlink/plans/lucidlink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucidlink-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lucidlink/rate-limits/lucidlink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lucidlink-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/lucidlink/authentication/lucidlink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucidlink-authentication.yml
- group: design
  href: https://artifacts.apis.io/lucidlink/conventions/lucidlink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lucidlink-conventions.yml
- group: design
  href: https://artifacts.apis.io/lucidlink/lifecycle/lucidlink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lucidlink-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lucidlink/changelog/lucidlink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lucidlink-changelog.yml
- group: build
  href: https://artifacts.apis.io/lucidlink/cli/lucidlink-cli.yml
  title: ''
  type: CLI
  url: cli/lucidlink-cli.yml
- group: build
  href: https://artifacts.apis.io/lucidlink/packages/lucidlink-packages.yml
  title: ''
  type: Packages
  url: packages/lucidlink-packages.yml
- group: build
  href: https://artifacts.apis.io/lucidlink/packages/lucidlink-packages.yml
  title: ''
  type: SDKs
  url: packages/lucidlink-packages.yml
- group: agent
  href: https://artifacts.apis.io/lucidlink/mcp/lucidlink-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lucidlink-mcp.yml
- group: build
  href: https://artifacts.apis.io/lucidlink/mcp/lucidlink-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lucidlink-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lucidlink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lucidlink/llms/lucidlink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucidlink-llms.txt
- group: design
  href: https://artifacts.apis.io/lucidlink/conformance/lucidlink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucidlink-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lucidlink/security/lucidlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucidlink-domain-security.yml
- group: start
  href: https://artifacts.apis.io/lucidlink/sandbox/lucidlink-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lucidlink-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/lucidlink/terms/lucidlink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lucidlink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lucidlink/privacy/lucidlink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lucidlink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lucidlink/compliance/lucidlink-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lucidlink-compliance.yml
- group: other
  href: https://artifacts.apis.io/lucidlink/eligibility/lucidlink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lucidlink-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lucidlink/lucidlink-skills
created: '2026-08-25'
description: 'LucidLink Corp. is a cloud file-streaming company whose product is a "filespace" — a shared, cloud-native filesystem that mounts on macOS, Windows, Linux, iOS and Android and streams only the bytes an application actually asks for, so distributed teams can open multi-gigabyte media, design and AEC files directly from S3 object storage without syncing or downloading them first. LucidLink is built around a zero-knowledge encryption model in which the customer holds the keys, which shapes its developer surface: the LucidLink Developer Platform ships a public cloud Service API for domain, filespace and billing management (OAuth2 client-credentials, Swagger 2.0 reference published at api.lucidlink.com), a self-hosted Management API delivered as a Docker container so administrative calls never traverse LucidLink infrastructure, a beta Python SDK on PyPI, LucidLink Connect for linking external S3 objects into a filespace, and a beta MCP server that exposes filespace read, write, search,
  locking and audit operations as tools for MCP-compatible agents.'
finops:
- has_sources: true
  method: derived
  name: LucidLink Finops
  primary_unit: member
  service_category: ''
  slug: lucidlink-finops
  template: false
image: https://dhgs2q3hgrx0j.cloudfront.net/lucidlink_logo_846354e8f3.png
layout: provider
mcp_servers:
- description: 'Official LucidLink MCP server (beta). Gives MCP-compatible agents a shared, persistent

    LucidLink filespace they can read, write, search, lock and audit — the "shared data

    layer for agentic AI" LucidLi'
  name: LucidLink MCP Server
  slug: lucidlink-mcp-server
modified: '2026-08-25'
name: LucidLink
nav: Providers
network: true
overview: 'LucidLink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Billing API, Domain API, Filespace API, and 2 more. Tagged areas include Company, Cloud Storage, File Streaming, File Collaboration, and Media and Entertainment.


  The LucidLink catalog on APIs.io includes 1 Spectral governance ruleset.


  LucidLink''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: LucidLink Plans Pricing
  plan_count: 3
  slug: lucidlink-plans-pricing
- name: LucidLink Price Estimates
  plan_count: 0
  slug: lucidlink-price-estimates
random_paper: 39
rate_limits:
- limit_count: 0
  name: LucidLink Rate Limits
  slug: lucidlink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: LucidLink API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 3
  slug: lucidlink-rules
scopes:
- name: LucidLink Scopes
  scope_count: 0
  slug: lucidlink-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.73
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 49.2
    developer_ergonomics: 59.9
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 56.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lucidlink/lucidlink-2026-09-02T150334.png
security:
- kind: authentication
  name: LucidLink Authentication
  slug: lucidlink-authentication
  summary_line: oauth2/http-bearer · 3 schemes
- kind: domain-security
  name: LucidLink Domain Security
  slug: lucidlink-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: LucidLink Trust Center
  slug: lucidlink-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, ISO 27001, TPN (Trusted Partner Network), TPN Gold Shield, GDPR, CCPA
skill_count: 3
skills:
- name: lucidlink-agent-filespace-session
  slug: lucidlink-agent-filespace-session
  url: https://artifacts.apis.io/lucidlink/skills/lucidlink-agent-filespace-session.md
- name: lucidlink-onboard-team-member
  slug: lucidlink-onboard-team-member
  url: https://artifacts.apis.io/lucidlink/skills/lucidlink-onboard-team-member.md
- name: lucidlink-provision-project-filespace
  slug: lucidlink-provision-project-filespace
  url: https://artifacts.apis.io/lucidlink/skills/lucidlink-provision-project-filespace.md
slug: lucidlink
tags:
- Company
- Cloud Storage
- File Streaming
- File Collaboration
- Media and Entertainment
- Object Storage
- Developer Platform
- MCP
- AI Agents
- Zero-Knowledge Encryption
website: https://www.lucidlink.com/
---
