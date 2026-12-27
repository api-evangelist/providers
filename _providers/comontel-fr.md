---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public read-only MCP server (Streamable HTTP, JSON-RPC over POST, no authentication) published by Comontel (Flytel SAS) for AI agents. Per its documentation at /mcp/info it exposes 18 tools covering C
  name: Comontel MCP Server
  slug: comontel-mcp-server
- description: CC BY 4.0 open dataset published by Flytel SAS under the Comontel brand, comparing 32 no-commitment professional mobile plans from eight French operators (prices excl. VAT, data in France/Switzerland/
  name: Comontel Open Data - Business Mobile Plans France/Switzerland/Europe
  slug: comontel-open-data
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/comontel-fr/rate-limits/comontel-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comontel-fr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/comontel-fr/plans/comontel-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comontel-fr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/comontel-fr/changelog/comontel-fr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comontel-fr-changelog.yml
- group: design
  href: https://artifacts.apis.io/comontel-fr/conventions/comontel-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comontel-fr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/comontel-fr/security/comontel-fr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/comontel-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comontel-fr/authentication/comontel-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comontel-fr-authentication.yml
- group: design
  href: https://artifacts.apis.io/comontel-fr/lifecycle/comontel-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comontel-fr-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/comontel-fr/llms/comontel-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comontel-fr-llms.txt
- group: build
  href: https://artifacts.apis.io/comontel-fr/mcp/comontel-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/comontel-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/comontel-fr/mcp/comontel-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comontel-fr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/comontel-fr/well-known/comontel-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/comontel-fr-security.txt
- group: agent
  href: https://artifacts.apis.io/comontel-fr/well-known/comontel-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comontel-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/comontel-fr/hosts/comontel-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comontel-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/comontel-fr/vendors/comontel-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comontel-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/comontel-fr/security/comontel-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comontel-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comontel-fr/security/comontel-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comontel-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comontel.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://comontel.fr/guides
- group: operate
  title: ''
  type: Support
  url: https://comontel.fr/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://comontel.fr/aide
- group: commercial
  title: ''
  type: Pricing
  url: https://comontel.fr/forfaits
- group: start
  title: ''
  type: SignUp
  url: https://comontel.fr/souscrire
- group: operate
  title: ''
  type: Contact
  url: https://comontel.fr/contact
- group: company
  title: ''
  type: About
  url: https://comontel.fr/a-propos
- group: company
  title: ''
  type: Press
  url: https://comontel.fr/presse
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comontel.fr/conditions-generales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comontel.fr/confidentialite
- group: commercial
  title: ''
  type: LegalNotice
  url: https://comontel.fr/mentions-legales
- group: agent
  title: ''
  type: LLMsTxt
  url: https://comontel.fr/llms.txt
- group: docs
  title: ''
  type: MCPServerDocumentation
  url: https://comontel.fr/mcp/info
- group: other
  title: ''
  type: Feed
  url: https://comontel.fr/feed.xml
- group: other
  href: https://artifacts.apis.io/comontel-fr/privacy/comontel-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comontel-fr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comontel-fr/eligibility/comontel-fr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comontel-fr-eligibility.yml
created: '2026-11-04'
description: 'Comontel is a French professional mobile operator (MVNO on the Orange network), a brand of Flytel SAS (Paris), aimed first at self-employed workers, artisans and small businesses based in France who work or travel between France and Switzerland, and open to any French company or association with a SIREN number. Its no-commitment business plans (Essentiel, Pro, Business, from 9.90 EUR excl. VAT) include unlimited calls, SMS and MMS within France and between France, Switzerland and Europe, with separate data allowances for France and for Europe/Switzerland/Andorra. Comontel publishes an llms.txt index, a CC BY 4.0 open dataset of business mobile plans, and a public read-only MCP server (Streamable HTTP, no authentication) at https://comontel.fr/mcp exposing tools for plans, offer search, comparison, fleet cost, roaming by country, eligibility, FAQ and guides. Original French self-description: "L''opérateur mobile des pros de la frontière".'
image: https://comontel.fr/og/accueil?v=a876784a3e
layout: provider
mcp_servers:
- description: 'Official public read-only MCP server published by Comontel. Tool list captured live from tools/list on 2026-11-04 (initialize HTTP 200, tools/list HTTP 200, 18 tools). GET on the endpoint answers 405 '
  name: Comontel MCP Server
  slug: comontel-mcp-server
modified: '2026-11-04'
name: Comontel
nav: Providers
network: true
overview: 'Comontel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Mobile, MVNO, and Cross-Border.


  Comontel''s developer surface includes changelog, authentication, documentation, support, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Comontel Plans Pricing
  plan_count: 3
  slug: comontel-fr-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Comontel Rate Limits
  slug: comontel-fr-rate-limits
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 20.4
      score: 24.4
      weight: 0.15
    base: 34.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 86.7
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Comontel Authentication
  slug: comontel-fr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Comontel Domain Security
  slug: comontel-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Comontel Vulnerability Disclosure
  slug: comontel-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: comontel-fr
tags:
- Company
- Telecommunications
- Mobile
- MVNO
- Cross-Border
- France
- Switzerland
- Small Business
- MCP
website: https://comontel.fr/
---
