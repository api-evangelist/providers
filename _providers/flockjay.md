---
access_model:
  confidence: high
  label: Demo request only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://flockjay.com/request-demo
  - plans/flockjay-plans-pricing.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Django REST Framework API behind the Flockjay platform. The API root at https://api.flockjay.com/api/ is anonymously readable and enumerates 20 collections across an unversioned v1 tree (events, quest
  name: Flockjay API
  slug: flockjay-api
- description: Hosted, first-party Model Context Protocol server that gives AI assistants read access to a customer's enablement data — rep certification and learning progress, coaching scorecards and call scores, a
  name: Flockjay MCP Server
  slug: flockjay-mcp-server
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://flockjay.com
- group: start
  title: ''
  type: Login
  url: https://flockjay.com/login
- group: build
  title: ''
  type: Integrations
  url: https://flockjay.com/product/integrations
- group: company
  title: ''
  type: Blog
  url: https://flockjay.com/resources/blog
- group: operate
  title: ''
  type: Support
  url: https://flockjay.com/resources/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Flockjay
- group: auth
  title: ''
  type: TrustCenter
  url: https://flockjay.com/product/trust-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flockjay.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flockjay.com/legal/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/flockjay/mcp/flockjay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flockjay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flockjay/well-known/flockjay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flockjay-well-known.yml
- group: auth
  href: https://artifacts.apis.io/flockjay/authentication/flockjay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flockjay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flockjay/scopes/flockjay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flockjay-scopes.yml
- group: design
  href: https://artifacts.apis.io/flockjay/conventions/flockjay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flockjay-conventions.yml
- group: design
  href: https://artifacts.apis.io/flockjay/errors/flockjay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flockjay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flockjay/data-model/flockjay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flockjay-data-model.yml
- group: design
  href: https://artifacts.apis.io/flockjay/conformance/flockjay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flockjay-conformance.yml
- group: design
  href: https://artifacts.apis.io/flockjay/lifecycle/flockjay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flockjay-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/flockjay/plans/flockjay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flockjay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flockjay/rate-limits/flockjay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flockjay-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/flockjay/packages/flockjay-packages.yml
  title: ''
  type: Packages
  url: packages/flockjay-packages.yml
- group: agent
  href: https://artifacts.apis.io/flockjay/llms/flockjay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flockjay-llms.txt
- group: auth
  href: https://artifacts.apis.io/flockjay/security/flockjay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flockjay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flockjay/security/flockjay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flockjay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flockjay/security/flockjay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flockjay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flockjay/security/flockjay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flockjay-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/flockjay/terms/flockjay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flockjay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flockjay/privacy/flockjay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flockjay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flockjay/eligibility/flockjay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flockjay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flockjay/data-license/flockjay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flockjay-data-license.yml
created: '2026-07-17'
description: 'Flockjay is a sales enablement platform that helps revenue teams capture, organize, and scale their best practices. It combines a learning management system, a content and knowledge management system, and AI-powered coaching — including semantic search across sales content, real-time deal and rep coaching, call scoring, and pitch grading — so sales leaders, revenue operations, and enablement professionals can onboard reps faster and reinforce winning behaviors. Flockjay advertises 50+ integrations with tools such as Gong, Chorus, Clari Copilot, Slack, Microsoft Teams, Zoom, Salesforce and Okta, and is backed by Lightspeed Venture Partners, e.ventures and Salesforce Ventures. Flockjay runs a Django REST Framework API at api.flockjay.com whose root anonymously enumerates 20 collections across two version trees, and a hosted, OAuth 2.1-protected Model Context Protocol server at api.flockjay.com/mcp that it announced on its own blog. Neither is documented: there is no developer
  portal, no API reference, no OpenAPI, no SDK and no pricing page anywhere on flockjay.com.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flockjay.png
json_schemas:
- name: Flockjay Events Options Metadata
  property_count: 0
  slug: flockjay-events-options-metadata
layout: provider
mcp_servers:
- description: Flockjay operates a first-party, hosted Model Context Protocol server that gives AI assistants read access to a customer's enablement data — rep certification and learning progress, coaching scorecard
  name: Flockjay MCP Server
  slug: flockjay-mcp-server
modified: '2026-08-14'
name: Flockjay
nav: Providers
network: true
overview: 'Flockjay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Enablement, Sales Training, LMS, and Revenue Operations.


  Flockjay''s developer surface includes engineering blog, support, authentication, and 27 more developer resources.'
plans:
- name: Flockjay Plans Pricing
  plan_count: 0
  slug: flockjay-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Flockjay Rate Limits
  slug: flockjay-rate-limits
scopes:
- name: Flockjay Scopes
  scope_count: 2
  slug: flockjay-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 18.4
      score: 44.8
      weight: 0.15
    base: 27.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.92
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 8.6
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 14.3
  previous_composite: 31.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Education & Research
    regime_id: education
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flockjay/flockjay-2026-07-25T214813.png
security:
- kind: authentication
  name: Flockjay Authentication
  slug: flockjay-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Flockjay Domain Security
  slug: flockjay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flockjay Vulnerability Disclosure
  slug: flockjay-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Flockjay Trust Center
  slug: flockjay-trust-center
  summary_line: trust center published
slug: flockjay
tags:
- Company
- Sales Enablement
- Sales Training
- LMS
- Revenue Operations
- AI Coaching
- Content Management
- Software-as-a-Service
- MCP
- Agent-Native
- OAuth
- Authentication
website: https://flockjay.com
---
