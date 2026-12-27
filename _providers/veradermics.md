---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.veradermics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veradermics.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veradermics.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.veradermics.com/contact-us/
- group: agent
  href: https://artifacts.apis.io/veradermics/mcp/veradermics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/veradermics-mcp.yml
- group: auth
  href: https://artifacts.apis.io/veradermics/authentication/veradermics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veradermics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/veradermics/scopes/veradermics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/veradermics-scopes.yml
- group: agent
  href: https://artifacts.apis.io/veradermics/well-known/veradermics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veradermics-well-known.yml
- group: design
  href: https://artifacts.apis.io/veradermics/conformance/veradermics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veradermics-conformance.yml
- group: auth
  href: https://artifacts.apis.io/veradermics/security/veradermics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veradermics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/veradermics/llms/veradermics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veradermics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/veradermics/plans/veradermics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veradermics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/veradermics/rate-limits/veradermics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veradermics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/veradermics/terms/veradermics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/veradermics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/veradermics/privacy/veradermics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veradermics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/veradermics/eligibility/veradermics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/veradermics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/veradermics/data-license/veradermics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/veradermics-data-license.yml
created: '2026-09-02'
description: Veradermics is a dermatologist-founded, late clinical-stage biopharmaceutical company headquartered in New Haven, Connecticut, developing first-in-class therapeutics for common dermatologic and aesthetic conditions. Its lead program, VDPHL01, is an oral, non-hormonal candidate for pattern hair loss in men and women, in Phase II/III trials — the first oral pattern-hair-loss trials in nearly thirty years and the first US trials in female pattern hair loss. A broader pipeline targets alopecia, warts, molluscum contagiosum and atopic dermatitis. The company closed an oversubscribed $150M Series C in October 2025 and completed a US IPO in February 2026 under the ticker MANE. Veradermics operates no public developer program, developer portal, SDK or documented API; the only machine-readable surfaces on its corporate host are WordPress platform plumbing — an RFC 8414 / RFC 9728 OAuth discovery chain and an auth-gated MCP server registered by the WordPress MCP Adapter.
image: https://veradermics.b-cdn.net/wp-content/uploads/2026/04/VERADERMICS-Website-OG-Option-1-2026APR23-V01-D.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.veradermics.com requiring OAuth.
  name: Veradermics MCP (WordPress MCP Adapter)
  slug: veradermics-mcp-wordpress-mcp-adapter
modified: '2026-09-02'
name: Veradermics
nav: Providers
network: true
overview: 'Veradermics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Healthcare.


  Veradermics'' developer surface includes support, authentication, and 15 more developer resources.'
plans:
- name: Veradermics Plans Pricing
  plan_count: 0
  slug: veradermics-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Veradermics Rate Limits
  slug: veradermics-rate-limits
scopes:
- name: Veradermics Scopes
  scope_count: 1
  slug: veradermics-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 16.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.3
  provenance:
    conformance: first-party
    mcp: site-plugin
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
screenshot: https://apis.io/screenshots/veradermics/veradermics-2026-10-11T132827.png
security:
- kind: authentication
  name: Veradermics Authentication
  slug: veradermics-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Veradermics Domain Security
  slug: veradermics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: veradermics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Healthcare
- Dermatology
- Clinical Trials
- Drug Development
website: https://www.veradermics.com/
---
