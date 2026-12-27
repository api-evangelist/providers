---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Millimetric Agentic Access
  operation_count: 7
  slug: millimetric-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.millimetric.ai
  baseurl_source: declared
  description: Link anonymous visitors to known users and honor deletion requests.
  name: Millimetric Identity API
  slug: millimetric-identity-api
- baseURL: https://api.millimetric.ai
  baseurl_source: declared
  description: Write events into a project.
  name: Millimetric Ingest API
  slug: millimetric-ingest-api
- baseURL: https://api.millimetric.ai
  baseurl_source: declared
  description: Query raw events and aggregated stats and attribution.
  name: Millimetric Read API
  slug: millimetric-read-api
arazzos:
- description: Track anonymously, identify on login, tag subsequent events, then read the user's history.
  name: Stitch an anonymous visitor to a known user
  slug: millimetric-anonymous-to-known
- description: Emit an event, then pull aggregate stats and the paid-vs-social attribution split.
  name: Capture an event and analyze traffic sources
  slug: millimetric-capture-and-analyze
- description: Confirm a user's events, then permanently delete them with a secret key.
  name: GDPR right-to-be-forgotten
  slug: millimetric-gdpr-delete
artifact_total: 21
collections:
- collection_type: open
  name: Millimetric Analytics Identity API
  slug: open-millimetric-identity-api
- collection_type: open
  name: Millimetric Analytics Identity Ingest API
  slug: open-millimetric-ingest-api
- collection_type: open
  name: Millimetric Analytics Identity Read API
  slug: open-millimetric-read-api
common:
- group: company
  title: ''
  type: Website
  url: https://millimetric.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.millimetric.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.millimetric.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.millimetric.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.millimetric.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: mailto:hello@millimetric.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://millimetric.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://millimetric.ai/signup
- group: start
  title: ''
  type: Login
  url: https://millimetric.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://millimetric.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://millimetric.ai/legal/privacy
- group: docs
  href: https://artifacts.apis.io/millimetric/openapi/_original/millimetric-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/millimetric-openapi.yml
- group: agent
  href: https://artifacts.apis.io/millimetric/mcp/millimetric-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/millimetric-mcp.yml
- group: build
  href: https://artifacts.apis.io/millimetric/mcp/millimetric-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/millimetric-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/millimetric/llms/millimetric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/millimetric-llms.txt
- group: auth
  href: https://artifacts.apis.io/millimetric/authentication/millimetric-authentication.yml
  title: ''
  type: Authentication
  url: authentication/millimetric-authentication.yml
- group: agent
  href: https://artifacts.apis.io/millimetric/agentic-access/millimetric-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/millimetric-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/millimetric/security/millimetric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/millimetric-domain-security.yml
- group: design
  href: https://artifacts.apis.io/millimetric/conventions/millimetric-conventions.yml
  title: ''
  type: Conventions
  url: conventions/millimetric-conventions.yml
- group: design
  href: https://artifacts.apis.io/millimetric/conventions/millimetric-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/millimetric-conventions.yml
- group: design
  href: https://artifacts.apis.io/millimetric/errors/millimetric-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/millimetric-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/millimetric/rate-limits/millimetric-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/millimetric-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/millimetric/plans/millimetric-plans.yml
  title: ''
  type: Plans
  url: plans/millimetric-plans.yml
- group: design
  href: https://artifacts.apis.io/millimetric/lifecycle/millimetric-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/millimetric-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/millimetric/packages/millimetric-packages.yml
  title: ''
  type: Packages
  url: packages/millimetric-packages.yml
- group: build
  href: https://artifacts.apis.io/millimetric/packages/millimetric-packages.yml
  title: ''
  type: SDKs
  url: packages/millimetric-packages.yml
- group: design
  href: https://artifacts.apis.io/millimetric/conformance/millimetric-conformance.yml
  title: ''
  type: Conformance
  url: conformance/millimetric-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://millimetric.ai/legal/dpa
- group: design
  href: https://artifacts.apis.io/millimetric/data-model/millimetric-data-model.yml
  title: ''
  type: DataModel
  url: data-model/millimetric-data-model.yml
- group: other
  href: https://artifacts.apis.io/millimetric/overlays/millimetric-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/millimetric-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/millimetric/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/millimetric/arazzo/millimetric-capture-and-analyze.yml
  title: Capture an event and analyze traffic sources
  type: Arazzo
  url: arazzo/millimetric-capture-and-analyze.yml
- group: design
  href: https://artifacts.apis.io/millimetric/arazzo/millimetric-anonymous-to-known.yml
  title: Stitch an anonymous visitor to a known user
  type: Arazzo
  url: arazzo/millimetric-anonymous-to-known.yml
- group: design
  href: https://artifacts.apis.io/millimetric/arazzo/millimetric-gdpr-delete.yml
  title: GDPR right-to-be-forgotten
  type: Arazzo
  url: arazzo/millimetric-gdpr-delete.yml
- group: commercial
  href: https://artifacts.apis.io/millimetric/terms/millimetric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/millimetric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/millimetric/privacy/millimetric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/millimetric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/millimetric/compliance/millimetric-compliance.yml
  title: ''
  type: Attestations
  url: compliance/millimetric-compliance.yml
- group: other
  href: https://artifacts.apis.io/millimetric/eligibility/millimetric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/millimetric-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/millimetric/data-license/millimetric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/millimetric-data-license.yml
created: '2026-07-17'
description: Millimetric is API-first, privacy-respecting web and product analytics for developers, indie startups ("vibe coders"), and AI agents. It captures events over a simple REST API (/v1/track, /v1/batch, /v1/identify, /v1/query, /v1/stats, /v1/sources), a ~1.8 KB browser SDK, and a zero-dependency Node SDK, with a built-in attribution classifier that splits paid versus organic social traffic (the Facebook social-vs-paid split). It stores no cookies and no raw IPs — GDPR/CCPA compliant, with a /v1/forget right-to-be-forgotten endpoint — and ships a first-class hosted Model Context Protocol (MCP) server so AI agents emit and query analytics natively. Backed by Seedcamp.
finops:
- has_sources: true
  method: derived
  name: Millimetric Finops
  primary_unit: events
  service_category: ''
  slug: millimetric-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/millimetric.png
layout: provider
mcp_servers:
- description: Millimetric ships a first-class, hosted Model Context Protocol server. Any MCP client (Claude Code, Claude Desktop, MCP Inspector, custom agents) connects with a server-side key and uses the same oper
  name: Millimetric MCP Server
  slug: millimetric-mcp-yml
modified: '2026-08-13'
name: Millimetric
nav: Providers
network: true
overview: 'Millimetric publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Identity API, Ingest API, and Read API. Tagged areas include Company, Analytics, Web Analytics, Product Analytics, and Attribution.


  The Millimetric catalog on APIs.io includes 1 Spectral governance ruleset.


  Millimetric''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 32 more developer resources.'
plans:
- name: Millimetric Plans
  plan_count: 3
  slug: millimetric-plans
- name: Millimetric Price Estimates
  plan_count: 0
  slug: millimetric-price-estimates
random_paper: 19
rate_limits:
- limit_count: 2
  name: Millimetric Rate Limits
  slug: millimetric-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Millimetric API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: millimetric-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.95
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 16.9
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/millimetric/millimetric-2026-08-07T172916.png
security:
- kind: authentication
  name: Millimetric Authentication
  slug: millimetric-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Millimetric Domain Security
  slug: millimetric-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: Honor a GDPR/CCPA right-to-be-forgotten request
  slug: millimetric-gdpr-forget
  url: https://artifacts.apis.io/millimetric/skills/millimetric-gdpr-forget.md
- name: Stitch anonymous visitors to known users
  slug: millimetric-identify-and-attribute
  url: https://artifacts.apis.io/millimetric/skills/millimetric-identify-and-attribute.md
- name: Instrument a product and report on traffic sources
  slug: millimetric-instrument-and-report
  url: https://artifacts.apis.io/millimetric/skills/millimetric-instrument-and-report.md
slug: millimetric
tags:
- Company
- Analytics
- Web Analytics
- Product Analytics
- Attribution
- Privacy
- MCP
- AI Agents
- Event
- Developer Tools
website: https://millimetric.ai
---
