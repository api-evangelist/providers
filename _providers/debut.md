---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-facing commerce API for Debut's direct-to-consumer skincare brand DEINDE. It is a Shopify-hosted Universal Commerce Protocol (UCP) service exposed over MCP at https://www.deinde.com/api/ucp/
  name: DEINDE Commerce (UCP MCP)
  slug: deinde-commerce-ucp-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/debut/security/debut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.debutbiotech.com/
- group: other
  title: ''
  type: Product
  url: https://www.debutbiotech.com/platform
- group: company
  title: ''
  type: About
  url: https://www.debutbiotech.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.debutbiotech.com/news
- group: company
  title: ''
  type: News
  url: https://www.debutbiotech.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.debutbiotech.com/contact-us
- group: operate
  title: ''
  type: Contact
  url: https://www.debutbiotech.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.debutbiotech.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.debutbiotech.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/debut-biotechnology
- group: other
  title: ''
  type: Store
  url: https://www.deinde.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.deinde.com/agents.md
- group: agent
  href: https://artifacts.apis.io/debut/mcp/debut-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/debut-mcp.yml
- group: agent
  href: https://artifacts.apis.io/debut/llms/debut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/debut-llms.txt
- group: agent
  href: https://artifacts.apis.io/debut/well-known/debut-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/debut-well-known.yml
- group: auth
  href: https://artifacts.apis.io/debut/authentication/debut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/debut-authentication.yml
- group: auth
  href: https://artifacts.apis.io/debut/scopes/debut-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/debut-scopes.yml
- group: design
  href: https://artifacts.apis.io/debut/conventions/debut-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/debut-conventions.yml
- group: design
  href: https://artifacts.apis.io/debut/conventions/debut-conventions.yml
  title: ''
  type: Conventions
  url: conventions/debut-conventions.yml
- group: design
  href: https://artifacts.apis.io/debut/errors/debut-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/debut-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/debut/rate-limits/debut-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/debut-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/debut/plans/debut-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/debut-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/debut/conformance/debut-conformance.yml
  title: ''
  type: Conformance
  url: conformance/debut-conformance.yml
- group: agent
  href: https://artifacts.apis.io/debut/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/debut/lifecycle/debut-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/debut-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/debut/terms/debut-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/debut-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/debut/privacy/debut-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/debut-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/debut/eligibility/debut-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/debut-eligibility.yml
created: '2026-08-12'
description: 'Debut (Debut Biotechnology, Inc.) is a San Diego, California biotechnology company founded in 2019 by Dr. Joshua Britton that combines AI-driven molecular discovery, skin genomics and cell-free biomanufacturing to create novel cosmetic active ingredients and finished skincare formulations. Its BeautyORB platform screens billions of candidate molecules in silico against a skin-health genomic dataset, and the company is vertically integrated from discovery through fermentation, scale-up and formulation, selling ingredients and brand-ready products to beauty manufacturers as well as running its own direct-to-consumer skincare brand, DEINDE. Debut has raised roughly $89M across Series A, Series B (led by BOLD, the L''Oreal venture fund) and later rounds, employs more than 80 people, and was named to the TIME100 Most Innovative Companies 2025. Debut sells molecules and formulations rather than software: debutbiotech.com publishes no developer program, no public API and no machine-readable
  API contract. Its only agent-reachable API surface is the Shopify-hosted Universal Commerce Protocol (UCP) MCP endpoint on its DEINDE storefront at www.deinde.com, which is live, unauthenticated for catalog and cart operations, and returns full JSON Schema tool definitions.'
image: https://cdn.prod.website-files.com/697a5ef4d9ca0a3187500d0b/697a5ef4d9ca0a3187500d47_Debut-Favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP; 13 tools listed.
  name: DEINDE Commerce (UCP MCP)
  slug: deinde-commerce-ucp-mcp
modified: '2026-08-12'
name: Debut
nav: Providers
network: true
overview: 'Debut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Beauty, Cosmetics, and Skincare.


  Debut''s developer surface includes engineering blog, product news, support, documentation, authentication, and 24 more developer resources.'
plans:
- name: Debut Plans Pricing
  plan_count: 0
  slug: debut-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Debut Rate Limits
  slug: debut-rate-limits
scopes:
- name: Debut Scopes
  scope_count: 4
  slug: debut-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 20.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.94
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 73.3
    operational_transparency: 0.0
  previous_composite: 22.9
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/debut/debut-2026-09-02T145225.png
security:
- kind: authentication
  name: Debut Authentication
  slug: debut-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Debut Domain Security
  slug: debut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: deinde-agentic-purchase
  slug: debut-deinde-agentic-purchase
  url: https://artifacts.apis.io/debut/skills/debut-deinde-agentic-purchase.md
slug: debut
tags:
- Company
- Biotechnology
- Beauty
- Cosmetics
- Skincare
- Ingredients
- Synthetic Biology
- Artificial Intelligence
- Manufacturing
- E-Commerce
- Agentic Commerce
website: https://www.debutbiotech.com/
---
