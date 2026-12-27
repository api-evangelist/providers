---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Highspot REST API provides programmatic access to the Highspot sales enablement platform, enabling management of content (spots and items), users, groups, pitches, domain settings, and analytics. '
  name: Highspot API
  slug: highspot-api
- description: The Highspot MCP Server leverages the Model Context Protocol to provide LLMs with access to sales content, knowledge, insights, and actions within Highspot. Enables searching content, accessing deal-s
  name: Highspot MCP Server
  slug: highspot-mcp-server
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/highspot/lifecycle/highspot-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/highspot-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/highspot/hosts/highspot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/highspot-hosts.yml
- group: build
  href: https://artifacts.apis.io/highspot/integrations/highspot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/highspot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/highspot/vendors/highspot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/highspot-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.highspot.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.highspot.com/leadership/
- group: auth
  href: https://artifacts.apis.io/highspot/security/highspot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/highspot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/highspot/security/highspot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/highspot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/highspot/security/highspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.highspot.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.highspot.com/integrations/
- group: build
  title: ''
  type: IntegrationDirectory
  url: https://exchange.highspot.com/integrations
- group: agent
  title: ''
  type: MCPServer
  url: https://www.highspot.com/product/mcp-server/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.highspot.com/pricing/
- group: operate
  title: ''
  type: Status
  url: https://status.highspot.com/
- group: auth
  title: ''
  type: Security
  url: https://www.highspot.com/trust/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.highspot.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.highspot.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://www.highspot.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.highspot.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/highspot
- group: build
  title: ''
  type: GitHub
  url: https://github.com/highspot
- group: commercial
  href: https://artifacts.apis.io/highspot/plans/highspot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/highspot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/highspot/rate-limits/highspot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/highspot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/highspot/finops/highspot-finops.yml
  title: ''
  type: FinOps
  url: finops/highspot-finops.yml
- group: agent
  href: https://artifacts.apis.io/highspot/well-known/highspot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/highspot-well-known.yml
- group: agent
  href: https://artifacts.apis.io/highspot/llms/highspot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highspot-llms.txt
- group: auth
  href: https://artifacts.apis.io/highspot/authentication/highspot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/highspot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/highspot/scopes/highspot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/highspot-scopes.yml
- group: design
  href: https://artifacts.apis.io/highspot/conventions/highspot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/highspot-conventions.yml
- group: design
  href: https://artifacts.apis.io/highspot/conformance/highspot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/highspot-conformance.yml
- group: auth
  href: https://artifacts.apis.io/highspot/security/highspot-trust-center.yml
  title: ''
  type: Compliance
  url: security/highspot-trust-center.yml
- group: design
  href: https://artifacts.apis.io/highspot/lifecycle/highspot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/highspot-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.highspot.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.highspot.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.highspot.com/
- group: operate
  title: ''
  type: Community
  url: https://community.highspot.com/
- group: operate
  title: ''
  type: Support
  url: https://www.highspot.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app.highspot.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.highspot.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/highspot
- group: commercial
  href: https://artifacts.apis.io/highspot/terms/highspot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/highspot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/highspot/privacy/highspot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/highspot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/highspot/compliance/highspot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/highspot-compliance.yml
- group: other
  href: https://artifacts.apis.io/highspot/eligibility/highspot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/highspot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/highspot/ai-preferences/highspot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/highspot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/highspot/data-license/highspot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/highspot-data-license.yml
created: '2026-06-13'
description: Highspot is a sales enablement and go-to-market platform whose API surface splits in two. A per-tenant REST API at https://api-{instance}.highspot.com/v1.0 covers spots, items, item content, users, groups, pitches and analytics, authenticated with an API client key and secret issued from account settings; it has no public reference and no published OpenAPI. Alongside it Highspot runs a first-party remote MCP server at https://mcp.highspot.com/mcp, verified live, secured with OAuth 2.1 (dynamic client registration, PKCE, scopes mcp:read / mcp:write / offline_access) and discoverable through RFC 8414 and RFC 9728 metadata documents. The MCP server exposes content search, instant answers, deal context, content recommendations, linked pitches, Digital Room generation and Highspot Agents to OpenAI, Anthropic and Microsoft Copilot clients. Both the MCP server and the Insights Layer APIs are gated to the top "Best" subscription tier.
finops:
- has_sources: true
  method: derived
  name: Highspot Finops
  primary_unit: ''
  service_category: ''
  slug: highspot-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/highspot.png
layout: provider
mcp_servers:
- description: ''
  name: Highspot MCP Server
  slug: https-www-highspot-com-product-mcp-server
- description: Highspot ships a first-party REMOTE Model Context Protocol server at https://mcp.highspot.com/mcp. It is a hosted HTTP MCP endpoint — an agent POSTs JSON-RPC to it directly; there is no npx/stdio pack
  name: Highspot MCP Server
  slug: highspot-mcp-server
modified: '2026-08-14'
name: Highspot
nav: Providers
network: true
overview: 'Highspot is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sales Enablement, Content Management, Pitch Analytics, CRM Integration, and Buyer Engagement.


  Highspot''s developer surface includes pricing, status page, privacy policy, engineering blog, GitHub presence, authentication, support, and 40 more developer resources.'
plans:
- name: Highspot Plans Pricing
  plan_count: 3
  slug: highspot-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Highspot Rate Limits
  slug: highspot-rate-limits
scopes:
- name: Highspot Scopes
  scope_count: 3
  slug: highspot-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    base: 39.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.89
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 78.3
    operational_transparency: 54.8
  previous_composite: 43.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/highspot/highspot-2026-06-20T182731.png
security:
- kind: authentication
  name: Highspot Authentication
  slug: highspot-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Highspot Domain Security
  slug: highspot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Highspot Vulnerability Disclosure
  slug: highspot-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Highspot Trust Center
  slug: highspot-trust-center
  summary_line: ISO 27001, GDPR
slug: highspot
tags:
- Sales Enablement
- Content Management
- Pitch Analytics
- CRM Integration
- Buyer Engagement
- Training
- Coaching
- Artificial Intelligence
- MCP Server
website: https://www.highspot.com/
---
