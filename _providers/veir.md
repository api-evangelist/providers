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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The single HTTP endpoint VEIR declares in its own RFC 9727 API catalog. It returns veir.com page content as text/markdown for agent consumption. Probed 2026-08-05: it returns HTTP 200 with content-typ'
  name: VEIR Markdown Content Endpoint
  slug: markdown
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://veir.com/
- group: company
  title: ''
  type: Blog
  url: https://veir.com/news
- group: operate
  title: Contact VEIR
  type: Support
  url: https://veir.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veir.com/privacy-policy
- group: commercial
  title: Supplier Terms & Conditions
  type: TermsOfService
  url: https://veir.com/suppliertermsandconditions
- group: agent
  href: https://artifacts.apis.io/veir/well-known/veir-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veir-well-known.yml
- group: other
  href: https://artifacts.apis.io/veir/well-known/veir-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/veir-api-catalog.json
- group: other
  href: https://artifacts.apis.io/veir/well-known/veir-robots.txt
  title: Content-Signal AI usage preference (robots.txt)
  type: ContentSignal
  url: well-known/veir-robots.txt
- group: agent
  href: https://artifacts.apis.io/veir/llms/veir-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veir-llms.txt
- group: auth
  href: https://artifacts.apis.io/veir/authentication/veir-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veir-authentication.yml
- group: other
  href: https://artifacts.apis.io/veir/well-known/veir-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/veir-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/veir/scopes/veir-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/veir-scopes.yml
- group: design
  href: https://artifacts.apis.io/veir/conventions/veir-conventions.yml
  title: ''
  type: Conventions
  url: conventions/veir-conventions.yml
- group: design
  href: https://artifacts.apis.io/veir/conformance/veir-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veir-conformance.yml
- group: auth
  href: https://artifacts.apis.io/veir/security/veir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veir-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/veir/terms/veir-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/veir-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/veir/privacy/veir-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veir-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://veir.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-08-05'
  detail: VEIR sells superconducting cable hardware, not software — veir.com serves an agent content layer (markdown twins, /sitemap.md, an RFC 9727 api-catalog) but the only API it names, https://veir.com/api/markdown, is a content endpoint that ignores its parameters, and the OIDC discovery document it publishes advertises authorization, token and JWKS endpoints that all return 404.
  evidence:
  - status: 200
    url: https://veir.com/.well-known/api-catalog
  - status: 200
    url: https://veir.com/api/markdown
  - status: 200
    url: https://veir.com/.well-known/openid-configuration
  - status: 404
    url: https://veir.com/oauth/token
  - status: 404
    url: https://veir.com/openapi.json
  - status: 404
    url: https://veir.com/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: VEIR is a superconducting power delivery company founded in 2019 and headquartered in Woburn, Massachusetts. It builds low- and medium-voltage high-temperature superconducting (HTS) transmission systems that carry five to ten times more power than conventional conductors at the same voltage level, with roughly 90% less resistive line loss, targeted at AI data center campuses, energy producers, utilities and OEMs. Investors include Microsoft's Climate Innovation Fund, National Grid Partners, Breakthrough Energy Ventures, Congruent Ventures, The Engine Ventures, Galvanize Climate Solutions, Piva Capital, Tyche Partners and VXI Capital. VEIR is a hardware company and publishes no product API or developer program, but it does publish a deliberate agent-facing content layer on veir.com — a markdown twin of every indexed page, a semantic index at /sitemap.md, an RFC 9727 API catalog, OpenID Connect and RFC 9728 OAuth protected-resource discovery documents, and a Content-Signal AI
  usage preference in robots.txt.
image: https://images.prismic.io/veir/ad7Kup1ZCF7ETMhn_veir-og-image.png?auto=format,compress&rect=0,0,1200,630&w=2400&h=1260
layout: provider
modified: '2026-08-05'
name: VEIR
nav: Providers
network: true
overview: 'VEIR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity, Data Center, and Infrastructure.


  VEIR''s developer surface includes engineering blog, support, authentication, and 15 more developer resources.'
random_paper: 38
scopes:
- name: VEIR Scopes
  scope_count: 3
  slug: veir-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.2
      score: 24.5
      weight: 0.15
    base: 19.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 21.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/veir/veir-2026-09-02T165605.png
security:
- kind: authentication
  name: VEIR Authentication
  slug: veir-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: VEIR Domain Security
  slug: veir-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veir
tags:
- Company
- Energy
- Electricity
- Data Center
- Infrastructure
- Superconductors
- Content
website: https://veir.com/
---
