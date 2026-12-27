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
    consent_identity: signal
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
- description: 'Agent-driven commerce surface for the AMUSED Co store implemented with the Universal Commerce Protocol (UCP) over MCP: catalog search/lookup, cart, checkout, fulfillment, discount and order capabiliti'
  name: AMUSED Co Commerce (UCP / MCP)
  slug: amused-co-commerce-ucp-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://amusedco.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amusedco.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amusedco.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/llms/thamarah-al-jill-co-llc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thamarah-al-jill-co-llc-llms.txt
- group: agent
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/well-known/thamarah-al-jill-co-llc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thamarah-al-jill-co-llc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/mcp/thamarah-al-jill-co-llc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thamarah-al-jill-co-llc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/authentication/thamarah-al-jill-co-llc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thamarah-al-jill-co-llc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/scopes/thamarah-al-jill-co-llc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/thamarah-al-jill-co-llc-scopes.yml
- group: design
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/conformance/thamarah-al-jill-co-llc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thamarah-al-jill-co-llc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/security/thamarah-al-jill-co-llc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thamarah-al-jill-co-llc-domain-security.yml
- group: design
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/conventions/thamarah-al-jill-co-llc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thamarah-al-jill-co-llc-conventions.yml
- group: design
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/lifecycle/thamarah-al-jill-co-llc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thamarah-al-jill-co-llc-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/terms/thamarah-al-jill-co-llc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thamarah-al-jill-co-llc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/eligibility/thamarah-al-jill-co-llc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thamarah-al-jill-co-llc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/thamarah-al-jill-co-llc/data-license/thamarah-al-jill-co-llc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thamarah-al-jill-co-llc-data-license.yml
created: '2026-07-17'
description: 'Thamarah Al-Jill Co LLC operates AMUSED Co (amusedco.com), a Saudi Arabia-based online marketplace for authenticated, curated pre-loved luxury — designer handbags and women''s clothing from houses such as Louis Vuitton, Hermes and Chanel at up to 70% off retail. Under a "Resell, Rebuy, Relove" model, buyers shop verified second-hand pieces (backed by a one-year authentication money-back guarantee) and sellers list their own unused items; payment options include credit card, Mada and Tamara. The store is a 500 Global portfolio company. It is built on Shopify and is fully agent-native: it publishes an /llms.txt agent guide and implements the Universal Commerce Protocol (UCP) over an MCP endpoint, with Shopify Customer Accounts OpenID Connect for buyer authentication.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thamarah-al-jill-co-llc.png
layout: provider
mcp_servers:
- description: 'AMUSED Co exposes an agent-native commerce surface via the Universal Commerce Protocol (UCP, https://ucp.dev), served over MCP by the underlying Shopify platform. The store''s /.well-known/ucp profile '
  name: Thamarah Al-Jill Co LLC MCP Server
  slug: amused-ucp-shopping
modified: '2026-07-21'
name: Thamarah Al-Jill Co LLC
nav: Providers
network: true
overview: 'Thamarah Al-Jill Co LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, Luxury, and Resale.


  Thamarah Al-Jill Co LLC''s developer surface includes authentication and 15 more developer resources.'
random_paper: 15
scopes:
- name: Thamarah Al-Jill Co LLC Scopes
  scope_count: 4
  slug: thamarah-al-jill-co-llc-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 17.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: platform-generated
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thamarah-al-jill-co-llc/thamarah-al-jill-co-llc-2026-09-02T163322.png
security:
- kind: authentication
  name: Thamarah Al-Jill Co LLC Authentication
  slug: thamarah-al-jill-co-llc-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Thamarah Al-Jill Co LLC Domain Security
  slug: thamarah-al-jill-co-llc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Buy pre-loved luxury from AMUSED Co
  slug: thamarah-al-jill-co-llc-buy-preloved-luxury
  url: https://artifacts.apis.io/thamarah-al-jill-co-llc/skills/thamarah-al-jill-co-llc-buy-preloved-luxury.md
slug: thamarah-al-jill-co-llc
tags:
- Company
- E-Commerce
- Marketplace
- Luxury
- Resale
- Fashion
- Agentic Commerce
- Shopify
- Saudi Arabia
website: https://amusedco.com
---
