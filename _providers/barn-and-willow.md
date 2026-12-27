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
- description: The storefront's agent-facing commerce surface, implementing the Universal Commerce Protocol (UCP) over a hosted MCP endpoint for catalog search, cart, checkout, fulfillment and order tracking. Checko
  name: Barn & Willow Agentic Commerce (UCP)
  slug: barn-willow-agentic-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://barnandwillow.com
- group: agent
  href: https://artifacts.apis.io/barn-and-willow/mcp/barn-and-willow-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/barn-and-willow-mcp.yml
- group: agent
  href: https://artifacts.apis.io/barn-and-willow/llms/barn-and-willow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/barn-and-willow-llms.txt
- group: agent
  href: https://artifacts.apis.io/barn-and-willow/well-known/barn-and-willow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/barn-and-willow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/barn-and-willow/authentication/barn-and-willow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/barn-and-willow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/barn-and-willow/scopes/barn-and-willow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/barn-and-willow-scopes.yml
- group: design
  href: https://artifacts.apis.io/barn-and-willow/conformance/barn-and-willow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/barn-and-willow-conformance.yml
- group: auth
  href: https://artifacts.apis.io/barn-and-willow/security/barn-and-willow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barn-and-willow-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://barnandwillow.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://barnandwillow.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/barn-and-willow/terms/barn-and-willow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barn-and-willow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barn-and-willow/privacy/barn-and-willow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barn-and-willow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/barn-and-willow/eligibility/barn-and-willow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/barn-and-willow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/barn-and-willow/ai-preferences/barn-and-willow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/barn-and-willow-ai-preferences.yml
created: '2026-07-17'
description: 'Barn & Willow is a direct-to-consumer home furnishings brand specializing in made-to-measure window treatments — custom drapery, curtains, roman shades and blinds in natural fabrics such as linen, cotton and velvet. The company sells online at barnandwillow.com, a Shopify-hosted storefront, offering free fabric swatches, measuring guides and design consultations. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network, the storefront exposes a real agentic-commerce surface: a Universal Commerce Protocol (UCP) merchant profile and hosted MCP endpoint for agent-driven shopping, Shopify Customer Account OAuth 2.0 / OpenID Connect authentication, and an llms.txt agent-instructions document.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/barn-and-willow.png
layout: provider
mcp_servers:
- description: Remote MCP server at barnandwillow.com over HTTP; 5 tools listed.
  name: Barn & Willow MCP Server
  slug: barn-and-willow-ucp-shopping
modified: '2026-07-18'
name: Barn & Willow
nav: Providers
network: true
overview: 'Barn & Willow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Home Furnishings, and Window Treatments.


  Barn & Willow''s developer surface includes authentication and 13 more developer resources.'
random_paper: 6
scopes:
- name: Barn & Willow Scopes
  scope_count: 4
  slug: barn-and-willow-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 17.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 19.2
  provenance:
    conformance: first-party
    mcp: platform-generated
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/barn-and-willow/barn-and-willow-2026-08-07T162148.png
security:
- kind: authentication
  name: Barn & Willow Authentication
  slug: barn-and-willow-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Barn & Willow Domain Security
  slug: barn-and-willow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: barn-and-willow
tags:
- Company
- E-Commerce
- Retail
- Home Furnishings
- Window Treatments
- Agentic Commerce
- Shopify
- Direct to Consumer
website: https://barnandwillow.com
---
