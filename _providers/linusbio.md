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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The agent-callable commerce surface for LinusBio''s Traced environmental exposure test, served from the traced.life storefront. It implements the Universal Commerce Protocol (UCP) 2026-04-08 over MCP: '
  name: Traced UCP Commerce (MCP)
  slug: linusbio-traced-ucp-commerce
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.linusbio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.linusbio.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.clearstrandasd.com/support/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traced.life/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traced.life/policies/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://traced.life/products/test
- group: docs
  title: ''
  type: Documentation
  url: https://traced.life/agents.md
- group: start
  title: ''
  type: GettingStarted
  url: https://traced.life/agents.md
- group: agent
  href: https://artifacts.apis.io/linusbio/llms/linusbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linusbio-llms.txt
- group: agent
  href: https://artifacts.apis.io/linusbio/well-known/linusbio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linusbio-well-known.yml
- group: agent
  href: https://artifacts.apis.io/linusbio/mcp/linusbio-traced-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/linusbio-traced-mcp.yml
- group: auth
  href: https://artifacts.apis.io/linusbio/authentication/linusbio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linusbio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linusbio/scopes/linusbio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linusbio-scopes.yml
- group: design
  href: https://artifacts.apis.io/linusbio/conventions/linusbio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linusbio-conventions.yml
- group: design
  href: https://artifacts.apis.io/linusbio/conventions/linusbio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/linusbio-conventions.yml
- group: design
  href: https://artifacts.apis.io/linusbio/conformance/linusbio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linusbio-conformance.yml
- group: design
  href: https://artifacts.apis.io/linusbio/lifecycle/linusbio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linusbio-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/linusbio/plans/linusbio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linusbio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/linusbio/rate-limits/linusbio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linusbio-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/linusbio/security/linusbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linusbio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/linusbio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/linusbio/conformance/linusbio-conformance.yml
  title: ''
  type: Compliance
  url: conformance/linusbio-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/linusbio/terms/linusbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/linusbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/linusbio/privacy/linusbio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/linusbio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/linusbio/eligibility/linusbio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/linusbio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/linusbio/ai-preferences/linusbio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/linusbio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/linusbio/data-license/linusbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/linusbio-data-license.yml
created: '2026-08-25'
description: LinusBio (Linus Biotechnology Inc.) is a New York-based precision-medicine company spun out of the Mount Sinai Institute for Exposomic Research that commercializes "temporal exposomics sequencing" — a robotics, laser-ablation and mass-spectrometry platform that reads a single strand of hair like growth rings to reconstruct hundreds of time-resolved measurements of a person's chemical and biological exposures, then runs them through an AI pipeline to produce biomarkers. Its clinical product ClearStrand-ASD (formerly StrandDx-ASD) is an FDA Breakthrough Device-designated laboratory developed test run in a CLIA-certified lab to help rule out autism spectrum disorder in children from one month to ten years of age, and its consumer product Traced is a $299 at-home environmental exposure test measuring 15 elements across a 30-day timeline. LinusBio publishes no developer program, no OpenAPI and no public REST API; its only machine-callable surface is the Shopify-hosted Universal Commerce
  Protocol (UCP) MCP endpoint on the traced.life storefront, through which an agent can search the catalog, build a cart and open a checkout for the Traced test under a buyer-approval rule.
image: https://www.linusbio.com/assets/site/apple-touch-icon.png
layout: provider
mcp_servers:
- description: 'LinusBio''s Traced consumer storefront at traced.life exposes a live, anonymous MCP endpoint implementing the Universal Commerce Protocol (UCP). A POST of tools/list returns HTTP 200 with 13 tools and '
  name: Traced UCP Commerce MCP Server
  slug: traced-ucp-commerce-mcp-server
modified: '2026-08-25'
name: LinusBio
nav: Providers
network: true
overview: 'LinusBio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Diagnostics, Precision Medicine, and Biotechnology.


  LinusBio''s developer surface includes engineering blog, support, pricing, documentation, getting-started guide, authentication, and 21 more developer resources.'
plans:
- name: LinusBio Plans Pricing
  plan_count: 0
  slug: linusbio-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: LinusBio Rate Limits
  slug: linusbio-rate-limits
scopes:
- name: LinusBio Scopes
  scope_count: 4
  slug: linusbio-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    base: 29.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.3
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.2
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linusbio/linusbio-2026-09-02T150259.png
security:
- kind: authentication
  name: LinusBio Authentication
  slug: linusbio-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LinusBio Domain Security
  slug: linusbio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: order-traced-exposure-test
  slug: linusbio-order-traced-test
  url: https://artifacts.apis.io/linusbio/skills/linusbio-order-traced-test.md
slug: linusbio
tags:
- Company
- Health
- Diagnostics
- Precision Medicine
- Biotechnology
- Exposomics
- Life Sciences
- Autism
- Commerce
- Agents
website: https://www.linusbio.com/
---
