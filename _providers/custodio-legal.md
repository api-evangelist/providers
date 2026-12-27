---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that connects Claude, ChatGPT and other MCP clients to a lawyer's Custodio Legal account. Access is granted by OAuth from inside Custodio and can be revoked from th
  name: Custodio Legal MCP Server
  slug: custodio-legal-mcp
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/custodio-legal/integrations/custodio-legal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/custodio-legal-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/custodio-legal/plans/custodio-legal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/custodio-legal-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/custodio-legal/conventions/custodio-legal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/custodio-legal-conventions.yml
- group: auth
  href: https://artifacts.apis.io/custodio-legal/authentication/custodio-legal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/custodio-legal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/custodio-legal/scopes/custodio-legal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/custodio-legal-scopes.yml
- group: design
  href: https://artifacts.apis.io/custodio-legal/lifecycle/custodio-legal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/custodio-legal-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/custodio-legal/llms/custodio-legal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/custodio-legal-llms.txt
- group: agent
  href: https://artifacts.apis.io/custodio-legal/llms/custodio-legal-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/custodio-legal-docs-llms.txt
- group: auth
  href: https://artifacts.apis.io/custodio-legal/well-known/custodio-legal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/custodio-legal-security.txt
- group: agent
  href: https://artifacts.apis.io/custodio-legal/well-known/custodio-legal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/custodio-legal-well-known.yml
- group: other
  href: https://artifacts.apis.io/custodio-legal/hosts/custodio-legal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/custodio-legal-hosts.yml
- group: other
  href: https://artifacts.apis.io/custodio-legal/vendors/custodio-legal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/custodio-legal-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://custodio.legal/
- group: auth
  href: https://artifacts.apis.io/custodio-legal/security/custodio-legal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/custodio-legal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/custodio-legal/security/custodio-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/custodio-legal-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.custodio.legal/
- group: docs
  title: ''
  type: UserManual
  url: https://docs.custodio.legal/manual/
- group: commercial
  title: ''
  type: Pricing
  url: https://custodio.legal/pricing
- group: start
  title: ''
  type: SignUp
  url: https://custodio.legal/app/sign-up
- group: start
  title: ''
  type: Login
  url: https://custodio.legal/app/sign-in
- group: operate
  title: ''
  type: Support
  url: https://custodio.legal/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://custodio.legal/estado-del-servicio
- group: auth
  title: ''
  type: Security
  url: https://custodio.legal/security
- group: auth
  title: ''
  type: Compliance
  url: https://custodio.legal/compliance
- group: other
  title: ''
  type: SubProcessors
  url: https://custodio.legal/subprocessors
- group: docs
  title: ''
  type: Guides
  url: https://custodio.legal/guias
- group: company
  title: ''
  type: AboutUs
  url: https://custodio.legal/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://custodio.legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://custodio.legal/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://custodio.legal/cookies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/custodio-legal/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CustodioLegal
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/custodio_legal/
- group: commercial
  href: https://artifacts.apis.io/custodio-legal/terms/custodio-legal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/custodio-legal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/custodio-legal/privacy/custodio-legal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/custodio-legal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/custodio-legal/compliance/custodio-legal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/custodio-legal-compliance.yml
- group: other
  href: https://artifacts.apis.io/custodio-legal/eligibility/custodio-legal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/custodio-legal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/custodio-legal/ai-preferences/custodio-legal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/custodio-legal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/custodio-legal/data-license/custodio-legal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/custodio-legal-data-license.yml
created: '2026-11-04'
description: Custodio Legal is a legal practice management and AI platform for solo lawyers and small law firms in Colombia, Ecuador, the Dominican Republic, Costa Rica, Uruguay, Argentina and Brazil. It registers a matter by its court case number, checks the judicial portal every day for new filings, puts them on the matter's timeline, and uses AI over the case documents to produce summaries, cited answers and draft Word briefs. It also includes deadline calculators and a remote MCP server (custodio.legal/mcp) for connecting Claude and ChatGPT. Custodio Legal is a brand of PENTEVARK S.A.S., a Colombian software company.
image: https://custodio.legal/static/images/og-image.jpg
layout: provider
mcp_servers:
- description: ''
  name: Custodio Legal MCP Server
  slug: mcp
modified: '2026-11-04'
name: Custodio Legal
nav: Providers
network: true
overview: 'Custodio Legal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Practice Management, and Judicial Monitoring.


  Custodio Legal''s developer surface includes authentication, documentation, pricing, signup flow, support, YouTube channel, and 33 more developer resources.'
plans:
- name: Custodio Legal Plans Pricing
  plan_count: 5
  slug: custodio-legal-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Custodio Legal Rate Limits
  slug: custodio-legal-rate-limits
scopes:
- name: Custodio Legal Scopes
  scope_count: 5
  slug: custodio-legal-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    base: 34.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.35
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Custodio Legal Authentication
  slug: custodio-legal-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Custodio Legal Domain Security
  slug: custodio-legal-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Custodio Legal Vulnerability Disclosure
  slug: custodio-legal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: custodio-legal
tags:
- Company
- Legal
- Legal Tech
- Practice Management
- Judicial Monitoring
- Artificial Intelligence
- MCP
- Latin America
- Colombia
website: https://custodio.legal/
---
