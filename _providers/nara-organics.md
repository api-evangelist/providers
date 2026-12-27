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
    agent_skills: documented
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-driven commerce over the Universal Commerce Protocol (UCP) on the Nara Organics Shopify storefront — catalog search, cart, and buyer-approved checkout via a published MCP endpoint, plus an unaut
  name: Nara Organics Commerce (UCP)
  slug: nara-organics-commerce-ucp
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://nara.com/blogs/the-feed
- group: company
  title: ''
  type: BlogRSS
  url: https://nara.com/blogs/the-feed.atom
- group: agent
  href: https://artifacts.apis.io/nara-organics/mcp/nara-organics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nara-organics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nara-organics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nara-organics/llms/nara-organics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nara-organics-llms.txt
- group: agent
  href: https://artifacts.apis.io/nara-organics/well-known/nara-organics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nara-organics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nara-organics/authentication/nara-organics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nara-organics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nara-organics/scopes/nara-organics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nara-organics-scopes.yml
- group: design
  href: https://artifacts.apis.io/nara-organics/conventions/nara-organics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nara-organics-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nara-organics/security/nara-organics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nara-organics-domain-security.yml
- group: design
  href: https://artifacts.apis.io/nara-organics/conformance/nara-organics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nara-organics-conformance.yml
- group: design
  href: https://artifacts.apis.io/nara-organics/lifecycle/nara-organics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nara-organics-lifecycle.yml
- group: docs
  title: ''
  type: Documentation
  url: https://nara.com/agents.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nara.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nara.com/policies/terms-of-service
- group: company
  title: ''
  type: Website
  url: https://nara.com/
- group: commercial
  href: https://artifacts.apis.io/nara-organics/terms/nara-organics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nara-organics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nara-organics/privacy/nara-organics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nara-organics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nara-organics/eligibility/nara-organics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nara-organics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nara-organics/ai-preferences/nara-organics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nara-organics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nara-organics/data-license/nara-organics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nara-organics-data-license.yml
created: '2026-07-17'
description: 'Nara Organics is a direct-to-consumer organic infant-formula brand, surfaced as a portfolio company of Initialized Capital and profiled in the API Evangelist network. It is not a traditional API provider, but its Shopify storefront at nara.com exposes a modern agent-native commerce surface: a published Universal Commerce Protocol (UCP) MCP endpoint for agent-driven catalog search, cart, and buyer-approved checkout; a Shopify Customer Account OIDC provider; and /llms.txt + /agents.md agent instructions covering the read-only product surface and the Shop Pay flow. The company is currently managing a voluntary infant-formula recall communicated through its storefront.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nara-organics.png
layout: provider
mcp_servers:
- description: Remote MCP server at nara-organics.myshopify.com; 5 tools listed.
  name: Nara Organics MCP Server
  slug: nara-organics-ucp
modified: '2026-10-06'
name: Nara Organics
nav: Providers
network: true
overview: 'Nara Organics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Commerce, Retail, and Shopify.


  Nara Organics'' developer surface includes engineering blog, authentication, documentation, and 18 more developer resources.'
random_paper: 37
scopes:
- name: Nara Organics Scopes
  scope_count: 4
  slug: nara-organics-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 19.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.9
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 21.9
  provenance:
    conformance: derived
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nara-organics/nara-organics-2026-08-07T184631.png
security:
- kind: authentication
  name: Nara Organics Authentication
  slug: nara-organics-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Nara Organics Domain Security
  slug: nara-organics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Buy from Nara Organics (UCP agent commerce)
  slug: nara-organics-agent-purchase
  url: https://artifacts.apis.io/nara-organics/skills/nara-organics-agent-purchase.md
slug: nara-organics
tags:
- Company
- Consumer
- Commerce
- Retail
- Shopify
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Infant Formula
website: https://nara.com/
---
