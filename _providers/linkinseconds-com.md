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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Link in Seconds Agentic Access
  operation_count: 6
  slug: linkinseconds-com-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://linkinseconds.com/api/v1
  baseurl_source: declared
  description: The Analytics API from Link in Seconds — 1 operation(s) for analytics.
  name: Link in Seconds Analytics API
  slug: linkinseconds-com-analytics-api
- baseURL: https://linkinseconds.com/api/v1
  baseurl_source: declared
  description: The Links API from Link in Seconds — 2 operation(s) for links.
  name: Link in Seconds Links API
  slug: linkinseconds-com-links-api
- baseURL: https://linkinseconds.com/api/v1
  baseurl_source: declared
  description: The Status API from Link in Seconds — 1 operation(s) for status.
  name: Link in Seconds Status API
  slug: linkinseconds-com-status-api
- baseURL: https://linkinseconds.com/api/v1
  baseurl_source: declared
  description: The Uploads API from Link in Seconds — 2 operation(s) for uploads.
  name: Link in Seconds Uploads API
  slug: linkinseconds-com-uploads-api
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/linkinseconds-com/integrations/linkinseconds-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/linkinseconds-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/linkinseconds-com/agentic-access/linkinseconds-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkinseconds-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/linkinseconds-com/plans/linkinseconds-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkinseconds-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkinseconds-com/rules/linkinseconds-com-rules.yml
  title: ''
  type: Spectral
  url: rules/linkinseconds-com-rules.yml
- group: design
  href: https://artifacts.apis.io/linkinseconds-com/json-ld/linkinseconds-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkinseconds-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkinseconds-com/vocabulary/linkinseconds-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkinseconds-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkinseconds-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkinseconds-com/data-model/linkinseconds-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkinseconds-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/linkinseconds-com/changelog/linkinseconds-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/linkinseconds-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/linkinseconds-com/conventions/linkinseconds-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/linkinseconds-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/linkinseconds-com/conventions/linkinseconds-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linkinseconds-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/linkinseconds-com/errors/linkinseconds-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkinseconds-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkinseconds-com/conformance/linkinseconds-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkinseconds-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkinseconds-com/llms/linkinseconds-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkinseconds-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkinseconds-com/mcp/linkinseconds-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linkinseconds-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/linkinseconds-com/well-known/linkinseconds-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linkinseconds-com-security.txt
- group: agent
  href: https://artifacts.apis.io/linkinseconds-com/well-known/linkinseconds-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkinseconds-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkinseconds-com/hosts/linkinseconds-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/linkinseconds-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkinseconds-com/vendors/linkinseconds-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/linkinseconds-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://linkinseconds.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkinseconds.com/terms
- group: auth
  title: ''
  type: Security
  url: https://linkinseconds.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkinseconds.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://linkinseconds.com/pricing
- group: start
  title: ''
  type: Login
  url: https://linkinseconds.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://linkinseconds.com/docs
- group: company
  title: ''
  type: Blog
  url: https://linkinseconds.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://linkinseconds.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://linkinseconds.com/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/linkinseconds-com/authentication/linkinseconds-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkinseconds-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linkinseconds-com/security/linkinseconds-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linkinseconds-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linkinseconds-com/security/linkinseconds-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkinseconds-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkinseconds.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linkinseconds.com/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Link in Seconds provides a browser‑based service that lets users upload files – PDFs, images, videos, audio, code, data archives and more – and instantly generate clean public links. Links can be password‑protected, set to expire, tracked for views, and even hosted as static HTML sites. Plans run from a free tier through Starter and Small to Pro ($9/mo or $89/yr, up to 20 GB per file) and Max ($19/mo, up to 50 GB per file), all with unlimited links. The founder Sunny Radadiya runs the service from Surat, India, focusing on simplicity and privacy.
image: https://linkinseconds.com/og?title=Send%20files%20as%20trackable%20links%20your%20clients%20just%20open&subtitle=Any%20file%2C%20one%20link%2C%20with%20tracking%20and%20a%20QR%20code&sig=34d695d8e349eaf7
json_schemas:
- name: AnalyticsReport
  property_count: 11
  slug: linkinseconds-com-analytics-report
- name: Link
  property_count: 5
  slug: linkinseconds-com-link
- name: LinkSummary
  property_count: 10
  slug: linkinseconds-com-link-summary
jsonld:
- class_count: 4
  name: Linkinseconds Com Context
  property_count: 26
  slug: linkinseconds-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at linkinseconds.com.
  name: Link in Seconds MCP Server
  slug: linkinseconds-com-mcp-yml
modified: '2026-11-17'
name: Link in Seconds
nav: Providers
network: true
overview: 'Link in Seconds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Analytics API, Links API, Status API, and 1 more. Tagged areas include File Sharing, Link Management, Software-as-a-Service, Cloud Storage, and Productivity.


  The Link in Seconds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Link in Seconds'' developer surface includes changelog, pricing, documentation, engineering blog, getting-started guide, API reference, authentication, and 27 more developer resources.'
plans:
- name: Link in Seconds Plans Pricing
  plan_count: 7
  slug: linkinseconds-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Link in Seconds API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 2
  slug: linkinseconds-com-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.47
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 63.3
    developer_ergonomics: 48.1
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linkinseconds-com/linkinseconds-com-2026-12-08T224834.png
security:
- kind: authentication
  name: Link in Seconds Authentication
  slug: linkinseconds-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Link in Seconds Domain Security
  slug: linkinseconds-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Link in Seconds Vulnerability Disclosure
  slug: linkinseconds-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: analytics
  slug: linkinseconds-com-analytics
  url: https://artifacts.apis.io/linkinseconds-com/skills/linkinseconds-com-analytics.md
slug: linkinseconds-com
tags:
- File Sharing
- Link Management
- Software-as-a-Service
- Cloud Storage
- Productivity
website: https://linkinseconds.com/
---
