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
    mcp_server: documented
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Cardless partner API surface used by brands to embed a co-branded credit card program: partner authentication (Basic-auth exchange of a partner-signed JWT for a bearer access token), application s'
  name: Cardless Partner API
  slug: partner-api
- description: A remote Model Context Protocol server published by Cardless at docs.cardless.com/mcp (Mintlify-hosted). It answers tools/list anonymously and exposes three read-oriented tools over the Cardless docum
  name: Cardless Docs MCP Server
  slug: docs-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.cardless.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cardless.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cardless.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cardless.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.cardless.com/help
- group: start
  title: ''
  type: SignUp
  url: https://app.cardless.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.cardless.com/terms_of_service/default/terms_of_service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.cardless.com/privacy_policy/default/privacy_policy.pdf
- group: other
  title: ''
  type: Customers
  url: https://www.cardless.com/customers
- group: company
  title: ''
  type: Careers
  url: https://www.cardless.com/careers
- group: agent
  href: https://artifacts.apis.io/cardless/mcp/cardless-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cardless-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cardless/well-known/cardless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardless-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cardless/scopes/cardless-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cardless-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cardless/authentication/cardless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardless-authentication.yml
- group: design
  href: https://artifacts.apis.io/cardless/conventions/cardless-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cardless-conventions.yml
- group: design
  href: https://artifacts.apis.io/cardless/conformance/cardless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardless-conformance.yml
- group: design
  href: https://artifacts.apis.io/cardless/lifecycle/cardless-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cardless-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cardless/components/cardless-components.yml
  title: ''
  type: Components
  url: components/cardless-components.yml
- group: auth
  href: https://artifacts.apis.io/cardless/security/cardless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardless-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cardless/llms/cardless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardless-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cardless/terms/cardless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cardless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cardless/privacy/cardless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardless/eligibility/cardless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cardless-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cardless/ai-preferences/cardless-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cardless-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cardless/data-license/cardless-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cardless-data-license.yml
created: '2026-08-01'
description: Cardless, Inc. is a San Francisco fintech that operates an embedded co-branded credit card platform, letting consumer brands launch and run their own credit card programs natively inside their own apps and websites. The platform pairs a partner API surface with pre-built components covering the full credit journey — application and identity verification, real-time decisioning, checkout with instant virtual cards, card management and transaction disputes — while Cardless handles issuing-bank relationships, card production, underwriting, fraud, KYC/AML compliance, servicing and support behind the scenes. It is network-agnostic across Visa, Mastercard and American Express. Named partners include Coinbase (Coinbase One Card), Bilt, Qatar Airways Privilege Club, Alibaba.com, LATAM Airlines, Avianca LifeMiles, TAP Air Portugal and Avelo Airlines. Developer documentation at docs.cardless.com is gated behind a partner login, so no public OpenAPI, SDKs or sandbox credentials are published.
image: https://framerusercontent.com/images/hm4RTByVdin3oyQTHY2rMm9doQ.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cardless.com over HTTP; 3 tools listed.
  name: Cardless Docs
  slug: cardless-docs
modified: '2026-08-01'
name: Cardless
nav: Providers
network: true
overview: 'Cardless is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Credit Cards, and Card Issuing.


  Cardless'' developer surface includes documentation, engineering blog, support, signup flow, authentication, and 20 more developer resources.'
random_paper: 9
scopes:
- name: Cardless Scopes
  scope_count: 1
  slug: cardless-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials/refreshToken
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    base: 19.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 21.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardless/cardless-2026-08-07T162953.png
security:
- kind: authentication
  name: Cardless Authentication
  slug: cardless-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Cardless Domain Security
  slug: cardless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardless
tags:
- Company
- Financial Services
- Fintech
- Credit Cards
- Card Issuing
- Embedded Finance
- Payments
- Banking as a Service
- Lending
- Co-Branded Cards
- Loyalty
website: https://www.cardless.com/
---
