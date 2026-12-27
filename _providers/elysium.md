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
    error_semantics: documented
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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Elysium Health's storefront implements the Universal Commerce Protocol (UCP) for agent-driven commerce, discoverable at https://www.elysiumhealth.com/.well-known/ucp. The merchant profile advertises t
  name: Elysium Health UCP Shopping (Agentic Commerce)
  slug: elysium-ucp-shopping
- description: Shopify Customer Accounts identity surface for elysiumhealth.com. OpenID Connect discovery is published at https://www.elysiumhealth.com/.well-known/openid-configuration (and mirrored at /.well-known/
  name: Elysium Health Customer Account (Shopify OIDC)
  slug: elysium-customer-account
- description: 'Read-only, unauthenticated storefront data endpoints published in Elysium Health''s agent policy: product listings at /products.json, per-product JSON at /products/{handle}.json, collection listings at'
  name: Elysium Health Storefront Product JSON
  slug: elysium-storefront-json
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.elysiumhealth.com/blogs/aging101.atom
- group: auth
  href: https://artifacts.apis.io/elysium/security/elysium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elysium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elysiumhealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.elysiumhealth.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://www.elysiumhealth.com/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.elysiumhealth.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.elysiumhealth.com/pages/support
- group: company
  title: ''
  type: Blog
  url: https://www.elysiumhealth.com/blogs/aging101
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ElysiumHealth
- group: start
  title: ''
  type: SignUp
  url: https://www.elysiumhealth.com/account/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elysiumhealth.com/collections/all
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elysiumhealth.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elysiumhealth.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/elysium/llms/elysium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elysium-llms.txt
- group: other
  href: https://artifacts.apis.io/elysium/llms/elysium-agents.md
  title: ''
  type: AgentsMD
  url: llms/elysium-agents.md
- group: agent
  href: https://artifacts.apis.io/elysium/well-known/elysium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elysium-well-known.yml
- group: agent
  href: https://artifacts.apis.io/elysium/mcp/elysium-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/elysium-mcp.yml
- group: auth
  href: https://artifacts.apis.io/elysium/authentication/elysium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elysium-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elysium/scopes/elysium-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/elysium-scopes.yml
- group: design
  href: https://artifacts.apis.io/elysium/conventions/elysium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elysium-conventions.yml
- group: design
  href: https://artifacts.apis.io/elysium/conformance/elysium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elysium-conformance.yml
- group: design
  href: https://artifacts.apis.io/elysium/lifecycle/elysium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/elysium-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elysium/data-model/elysium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elysium-data-model.yml
- group: design
  href: https://artifacts.apis.io/elysium/errors/elysium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elysium-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/elysium/skills/elysium-browse-catalog.md
  title: Browse the Elysium Health catalog
  type: AgentSkill
  url: skills/elysium-browse-catalog.md
- group: agent
  href: https://artifacts.apis.io/elysium/skills/elysium-agentic-purchase.md
  title: Purchase from Elysium Health over UCP with buyer approval
  type: AgentSkill
  url: skills/elysium-agentic-purchase.md
- group: commercial
  href: https://artifacts.apis.io/elysium/terms/elysium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/elysium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/elysium/privacy/elysium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elysium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elysium/eligibility/elysium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/elysium-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/elysium/ai-preferences/elysium-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/elysium-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/elysium/data-license/elysium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/elysium-data-license.yml
created: '2026-07-17'
description: Elysium Health is a New York-based consumer longevity and healthspan company founded in 2014 by MIT biologist Leonard Guarente, Eric Marcotulli, and Dan Alminana, and backed by General Catalyst since 2016. It translates academic aging research into direct-to-consumer supplements and diagnostics — Basis (NAD+ / nicotinamide riboside plus pterostilbene), Matter, Signal, Format, Mosaic, Cofactor, Vision, Senolytic Complex, Creatine+, and the Index biological-age epigenetic test — supported by a scientific advisory board that includes multiple Nobel laureates and by academic partnerships and clinical trials published through its Aging Research Center. Elysium publishes no traditional developer API program; its machine-readable surface is an agent-facing commerce stack on Shopify — a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a UCP MCP endpoint, a published llms.txt / agents.md agent policy, Shopify Customer Account OIDC discovery, and the storefront
  product/collection JSON endpoints.
image: https://www.elysiumhealth.com/cdn/shop/files/share_image_a1a0fd7d-58c0-4fe1-9193-9ca03a2dfcae.png?v=1629386234
layout: provider
mcp_servers:
- description: Remote MCP server at www.elysiumhealth.com over HTTP; 5 tools listed.
  name: Elysium Health MCP Server
  slug: elysium-health-ucp-shopping
modified: '2026-10-06'
name: Elysium Health
nav: Providers
network: true
overview: 'Elysium Health is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Longevity, Supplements, and Consumer Health.


  Elysium Health''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, pricing, authentication, and 24 more developer resources.'
random_paper: 16
scopes:
- name: Elysium Health Scopes
  scope_count: 4
  slug: elysium-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 31.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.84
  coverage:
    artifact_dirs: 22
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.6
    discoverability: 80.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.8
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elysium/elysium-2026-07-25T213214.png
security:
- kind: authentication
  name: Elysium Health Authentication
  slug: elysium-authentication
  summary_line: openIdConnect/oauth2/none · 4 schemes
- kind: domain-security
  name: Elysium Health Domain Security
  slug: elysium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Purchase from Elysium Health over UCP with buyer approval
  slug: elysium-agentic-purchase
  url: https://artifacts.apis.io/elysium/skills/elysium-agentic-purchase.md
- name: Browse the Elysium Health catalog
  slug: elysium-browse-catalog
  url: https://artifacts.apis.io/elysium/skills/elysium-browse-catalog.md
slug: elysium
tags:
- Company
- Health
- Longevity
- Supplements
- Consumer Health
- Diagnostics
- Agentic Commerce
- Universal Commerce Protocol
- Shopify
- E-Commerce
- MCP
website: https://www.elysiumhealth.com/
---
