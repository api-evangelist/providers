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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Contrast Security Agentic Access
  operation_count: 8
  slug: contrast-security-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: REST API for interacting with Contrast TeamServer to manage applications, libraries, vulnerabilities, traces, servers, agents, and organization settings. Requires an API key, Authorization header form
  name: Contrast TeamServer REST API
  slug: rest-api
- baseURL: https://app.contrastsecurity.com/Contrast/api/ng
  baseurl_source: declared
  description: An application represents an executable unit of code that can be instrumented at runtime by an agent in Contrast. This can be a web app, microservice, or other runnable code and any dependencies inclu
  name: Contrast Security Applications API
  phrasing_intents:
  - id: getApplications
    intent: List applications in an organization
    question: Which applications does my organization have in Contrast Assess?
  - id: getApplication
    intent: Get one application
    question: How do I look up a single application by ID?
  phrasing_ops: 2
  slug: contrast-security-applications-api
- baseURL: https://app.contrastsecurity.com/Contrast/api/ng
  baseurl_source: declared
  description: An organization represents a grouping of user accounts in Contrast.
  name: Contrast Security Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: Get an organization
    question: How do I look up an organization by its ID?
  phrasing_ops: 1
  slug: contrast-security-organizations-api
- baseURL: https://app.contrastsecurity.com/Contrast/api/ng
  baseurl_source: declared
  description: A rule defines a data flow pattern used to categorize vulnerability and attack types. Some common rules are sql-injection, ssrf, and reflected-xss.
  name: Contrast Security Rules API
  phrasing_intents:
  - id: getRuleByRuleName
    intent: Get a rule by its name
    question: How do I look up a specific rule by name in Assess?
  phrasing_ops: 1
  slug: contrast-security-rules-api
- baseURL: https://app.contrastsecurity.com/Contrast/api/ng
  baseurl_source: declared
  description: Vulnerabilities detected in runtime by Contrast Assess are weaknesses in the application code that allow an attacker to cause harm.
  name: Contrast Security Vulnerabilities API
  phrasing_intents:
  - id: getVulnerabilities
    intent: List an organization's vulnerabilities
    question: What vulnerabilities exist across all my applications in an organization?
  - id: getVulnerability
    intent: Get one vulnerability
    question: How do I look up a single vulnerability by ID?
  - id: getVulnerabilitiesForApplication
    intent: List an application's vulnerabilities
    question: Which vulnerabilities are found in one application?
  - id: getVulnerabilityForApplication
    intent: Get one vulnerability in an application
    question: How do I fetch a single vulnerability within one application?
  phrasing_ops: 4
  slug: contrast-security-vulnerabilities-api
artifact_total: 27
asyncapis:
- description: ''
  name: Contrast Security Webhooks
  slug: contrast-security-webhooks
collections:
- collection_type: open
  name: Contrast Assess Applications API
  slug: open-contrast-security-applications-api
- collection_type: open
  name: Contrast Assess Applications Organizations API
  slug: open-contrast-security-organizations-api
- collection_type: open
  name: Contrast Assess Applications Rules API
  slug: open-contrast-security-rules-api
- collection_type: open
  name: Contrast Assess Applications Vulnerabilities API
  slug: open-contrast-security-vulnerabilities-api
- collection_type: open
  name: Contrast Assess API
  slug: open-contrast-security
common:
- group: auth
  href: https://artifacts.apis.io/contrast-security/well-known/contrast-security-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/contrast-security-status-security.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contrastsecurity.com/pricing-and-packaging
- group: commercial
  href: https://artifacts.apis.io/contrast-security/plans/contrast-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contrast-security-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contrast-security/rules/contrast-security-rules.yml
  title: ''
  type: Spectral
  url: rules/contrast-security-rules.yml
- group: design
  href: https://artifacts.apis.io/contrast-security/json-ld/contrast-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contrast-security-context.jsonld
- group: design
  href: https://artifacts.apis.io/contrast-security/vocabulary/contrast-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contrast-security-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/contrast-security/asyncapi/contrast-security-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/contrast-security-webhooks.yml
- group: design
  href: https://artifacts.apis.io/contrast-security/data-model/contrast-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contrast-security-data-model.yml
- group: operate
  href: https://artifacts.apis.io/contrast-security/changelog/contrast-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contrast-security-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.contrastsecurity.com/disclosure-policy
- group: design
  href: https://artifacts.apis.io/contrast-security/errors/contrast-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/contrast-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/contrast-security/conformance/contrast-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contrast-security-conformance.yml
- group: auth
  href: https://artifacts.apis.io/contrast-security/well-known/contrast-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/contrast-security-security.txt
- group: auth
  href: https://artifacts.apis.io/contrast-security/well-known/contrast-security-contrastsecurity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/contrast-security-contrastsecurity-security.txt
- group: agent
  href: https://artifacts.apis.io/contrast-security/well-known/contrast-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contrast-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/contrast-security/hosts/contrast-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contrast-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/contrast-security/vendors/contrast-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contrast-security-vendors.yml
- group: build
  href: https://artifacts.apis.io/contrast-security/packages/contrast-security-packages.yml
  title: ''
  type: SDKs
  url: packages/contrast-security-packages.yml
- group: build
  href: https://artifacts.apis.io/contrast-security/packages/contrast-security-packages.yml
  title: ''
  type: Packages
  url: packages/contrast-security-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.contrastsecurity.com/
- group: operate
  title: ''
  type: Support
  url: https://support.contrastsecurity.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.contrastsecurity.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.contrastsecurity.com/press/new-contrast-security-report-finds
- group: start
  title: ''
  type: Login
  url: https://cs004.contrastsecurity.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.contrastsecurity.com/en/java-quick-start-guide.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.contrastsecurity.jp/index.html?lang=ja
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contrastsecurity
- group: agent
  href: https://artifacts.apis.io/contrast-security/agentic-access/contrast-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/contrast-security-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/contrast-security/security/contrast-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contrast-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contrast-security/security/contrast-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contrast-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/contrast-security/authentication/contrast-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contrast-security-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/contrast-security
- group: company
  title: ''
  type: Website
  url: https://www.contrastsecurity.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.contrastsecurity.com
- group: docs
  title: ''
  type: API Docs
  url: https://api.contrastsecurity.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://api.contrastsecurity.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.contrastsecurity.com/security-influencers/rss.xml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://app.contrastsecurity.com/mcp
- group: agent
  title: MCP Server Source
  type: MCPServer
  url: https://github.com/Contrast-Security-OSS/mcp-contrast
- group: other
  href: https://artifacts.apis.io/contrast-security/capabilities/contrast-security-capability-edges.yml
  title: Contrast Security Business Capability Map
  type: CapabilityMap
  url: capabilities/contrast-security-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.contrastsecurity.com/contact-sales
- group: start
  title: ''
  type: Signup
  url: https://www.contrastsecurity.com/contrast-free-tools
- group: other
  href: https://artifacts.apis.io/contrast-security/compliance/contrast-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/contrast-security-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contrast-security-oss/contrast-security-mcp-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/contrast-security-oss/mcp-contrast
coverage:
  checked: '2026-10-04'
  detail: No OpenAPI or other machine‑readable contract found on the API host despite probing common spec endpoints.
  evidence:
  - status: 200
    url: https://api.contrastsecurity.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: Contrast Security is an application security platform that uses instrumentation-based agents to provide Interactive Application Security Testing (IAST), Runtime Application Self-Protection (RASP), and Software Composition Analysis (SCA) across Java, .NET, Node.js, Python, PHP, Go, and Ruby applications. The platform identifies, prioritizes, and defends against vulnerabilities and attacks in real time from inside running applications. Contrast's REST API enables programmatic access to TeamServer applications, libraries, vulnerabilities, and traces, authenticated via API key plus Authorization header (Base64 of username:service_key) and an Organization ID.
finops:
- has_sources: true
  method: derived
  name: Contrast Security Finops
  primary_unit: subscription
  service_category: ''
  slug: contrast-security-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/contrast-security.png
json_schemas:
- name: PageV4Application
  property_count: 11
  slug: contrast-security-page-v4-application
- name: V4Application
  property_count: 12
  slug: contrast-security-v4-application
- name: V4Organization
  property_count: 7
  slug: contrast-security-v4-organization
- name: V4Rule
  property_count: 10
  slug: contrast-security-v4-rule
- name: V4Vulnerability
  property_count: 17
  slug: contrast-security-v4-vulnerability
jsonld:
- class_count: 7
  name: Contrast Security Context
  property_count: 51
  slug: contrast-security-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: ''
  name: MCP Server Source
  slug: mcp-server-source
modified: '2026-07-12'
name: Contrast Security
nav: Providers
network: true
overview: 'Contrast Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Applications API, Organizations API, Rules API, and 2 more. Tagged areas include Application Security, AppSec, IAST, RASP, and Software Composition Analysis.


  The Contrast Security catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Contrast Security''s developer surface includes pricing, changelog, support, getting-started guide, authentication, documentation, engineering blog, and 38 more developer resources.'
plans:
- name: Contrast Security Plans Pricing
  plan_count: 3
  slug: contrast-security-plans-pricing
- name: Contrast Security Price Estimates
  plan_count: 0
  slug: contrast-security-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Contrast Security API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: contrast-security-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 61.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.37
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 62.1
    discoverability: 86.7
    operational_transparency: 50.0
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/contrast-security/contrast-security-2026-06-20T174948.png
security:
- kind: authentication
  name: Contrast Security Authentication
  slug: contrast-security-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Contrast Security Domain Security
  slug: contrast-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Contrast Security Vulnerability Disclosure
  slug: contrast-security-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: contrast-security
tags:
- Application Security
- AppSec
- IAST
- RASP
- Software Composition Analysis
- DevSecOps
- Runtime Protection
website: https://www.contrastsecurity.com
---
