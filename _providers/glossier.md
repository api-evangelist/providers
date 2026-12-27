---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-facing commerce surface for the Glossier storefront implementing the Universal Commerce Protocol over MCP: catalog search, cart, checkout, and fulfillment with a buyer-approval invariant on paym'
  name: Glossier Agent Commerce (UCP / MCP)
  slug: glossier-agent-commerce-ucp-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/glossier/mcp/glossier-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glossier-mcp.yml
- group: agent
  href: https://artifacts.apis.io/glossier/llms/glossier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glossier-llms.txt
- group: agent
  href: https://artifacts.apis.io/glossier/well-known/glossier-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glossier-well-known.yml
- group: auth
  href: https://artifacts.apis.io/glossier/authentication/glossier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glossier-authentication.yml
- group: auth
  href: https://artifacts.apis.io/glossier/scopes/glossier-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/glossier-scopes.yml
- group: design
  href: https://artifacts.apis.io/glossier/conformance/glossier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glossier-conformance.yml
- group: design
  href: https://artifacts.apis.io/glossier/conventions/glossier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glossier-conventions.yml
- group: auth
  href: https://artifacts.apis.io/glossier/security/glossier-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glossier-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.glossier.com/pages/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/glossier/security/glossier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glossier-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ucp.dev/2026-04-08/specification/overview/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glossier.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glossier.com/policies/terms-of-service
- group: company
  title: ''
  type: Website
  url: https://www.glossier.com
- group: commercial
  href: https://artifacts.apis.io/glossier/terms/glossier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glossier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glossier/privacy/glossier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glossier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glossier/eligibility/glossier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glossier-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glossier/ai-preferences/glossier-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glossier-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glossier/data-license/glossier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glossier-data-license.yml
created: '2026-07-17'
description: 'Glossier is a direct-to-consumer beauty and personal-care brand (skincare, makeup, body, and fragrance) that sells through its own Shopify-powered storefront at glossier.com. It reached the API Evangelist network as a portfolio company of Forerunner Ventures, Index Ventures, IVP, and Thrive Capital. Glossier does not publish a traditional developer program, but its storefront is agent-native: it implements the Universal Commerce Protocol (UCP) with a live MCP endpoint for agent-driven catalog search, cart, and buyer-approved checkout, publishes /llms.txt and /agents.md agent instructions, and exposes Shopify Customer Account OAuth2/OIDC authentication with a discoverable authorization server.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glossier.png
layout: provider
mcp_servers:
- description: Glossier's Shopify storefront exposes a live agent-commerce MCP endpoint via the Universal Commerce Protocol (UCP). The endpoint enumerates its tool schemas only after an agent supplies a valid UCP ag
  name: Glossier MCP Server
  slug: glossier-ucp-shopping
modified: '2026-07-19'
name: Glossier
nav: Providers
network: true
overview: 'Glossier is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Beauty, Cosmetics, and E-Commerce.


  Glossier''s developer surface includes authentication, documentation, and 17 more developer resources.'
random_paper: 32
scopes:
- name: Glossier Scopes
  scope_count: 4
  slug: glossier-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.26
      facet: regulatory
      mean: 15.1
      score: 43.5
      weight: 0.15
    base: 21.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 25.7
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glossier/glossier-2026-07-25T215930.png
security:
- kind: authentication
  name: Glossier Authentication
  slug: glossier-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Glossier Domain Security
  slug: glossier-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Glossier Vulnerability Disclosure
  slug: glossier-vulnerability-disclosure
  summary_line: no policy recorded
slug: glossier
tags:
- Company
- Consumer
- Beauty
- Cosmetics
- E-Commerce
- Retail
- Agentic Commerce
- Universal Commerce Protocol
- Shopify
- MCP
website: https://www.glossier.com
---
