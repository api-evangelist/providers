---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The ALEX Partner Integration API lets a Jellyvision partner — typically a benefits administration or enrollment platform — streamline and personalize the ALEX experience for its end users. Partners PO
  name: ALEX Partner Integration API
  slug: alex-partner-integration-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/jellyvision/rate-limits/jellyvision-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jellyvision-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.jellyvision.com/resources/blog/feed/
- group: auth
  href: https://artifacts.apis.io/jellyvision/security/jellyvision-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jellyvision-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.jellyvision.com/
- group: docs
  title: ''
  type: Documentation
  url: https://partner-api-docs.myalex.com/
- group: docs
  title: ''
  type: APIReference
  url: https://partner-api-docs.myalex.com/
- group: company
  title: ''
  type: Blog
  url: https://www.jellyvision.com/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.jellyvision.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://www.jellyvision.com/get-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jellyvision.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jellyvision.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jellyvision
- group: auth
  title: ''
  type: Compliance
  url: https://www.jellyvision.com/security/
- group: agent
  href: https://artifacts.apis.io/jellyvision/mcp/jellyvision-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jellyvision-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jellyvision/llms/jellyvision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jellyvision-llms.txt
- group: agent
  href: https://artifacts.apis.io/jellyvision/well-known/jellyvision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jellyvision-well-known.yml
- group: build
  href: https://artifacts.apis.io/jellyvision/packages/jellyvision-packages.yml
  title: ''
  type: Packages
  url: packages/jellyvision-packages.yml
- group: design
  href: https://artifacts.apis.io/jellyvision/conformance/jellyvision-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jellyvision-conformance.yml
- group: auth
  href: https://artifacts.apis.io/jellyvision/security/jellyvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jellyvision-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/jellyvision/plans/jellyvision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jellyvision-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/jellyvision/terms/jellyvision-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jellyvision-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jellyvision/privacy/jellyvision-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jellyvision-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jellyvision/compliance/jellyvision-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jellyvision-compliance.yml
- group: other
  href: https://artifacts.apis.io/jellyvision/eligibility/jellyvision-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jellyvision-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jellyvision/data-license/jellyvision-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jellyvision-data-license.yml
created: '2026-08-23'
description: Jellyvision (The Jellyvision Lab, Inc.) is a Chicago-based employee benefits engagement company and the maker of ALEX, a benefits decision-support, communication and administration platform used by employers, brokers and carriers to guide employees through medical, dental, vision, retirement, HSA/FSA and voluntary benefit choices. Its developer surface is the ALEX Partner Integration API — a partner-facing REST API documented publicly at partner-api-docs.myalex.com that lets benefits administration and enrollment platforms pre-populate end-user demographic and eligibility data, push per-plan premium and employer healthfund contribution tiers into an ALEX Session, and read back the medical, dental, vision, HSA and FSA selections a user made inside the ALEX experience. Authentication is OAuth 2.0 client credentials against an Auth0 tenant plus SAML 2.0 IdP-initiated single sign-on for the end-user experience.
image: https://www.jellyvision.com/wp-content/uploads/2023/12/Jellyvision_Generic.jpg
layout: provider
mcp_servers:
- description: Jellyvision serves a live, OAuth-protected Model Context Protocol server from its own marketing host. It was found by following RFC 9728 protected-resource metadata at https://www.jellyvision.com/.wel
  name: Jellyvision MCP Server
  slug: jellyvision-mcp-yml
modified: '2026-10-06'
name: Jellyvision
nav: Providers
network: true
overview: 'Jellyvision is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Benefits, Human Resources, Benefits Administration, and Benefits Enrollment.


  Jellyvision''s developer surface includes documentation, API reference, engineering blog, support, signup flow, and 20 more developer resources.'
plans:
- name: Jellyvision Plans Pricing
  plan_count: 0
  slug: jellyvision-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Jellyvision Rate Limits
  slug: jellyvision-rate-limits
scopes:
- name: Jellyvision Scopes
  scope_count: 0
  slug: jellyvision-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.9
      facet: regulatory
      mean: 16.6
      score: 29.3
      weight: 0.15
    base: 30.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.07
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 32.1
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jellyvision/jellyvision-2026-09-02T145934.png
security:
- kind: authentication
  name: Jellyvision Authentication
  slug: jellyvision-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Jellyvision Domain Security
  slug: jellyvision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jellyvision Trust Center
  slug: jellyvision-trust-center
  summary_line: SOC 2, HIPAA
slug: jellyvision
tags:
- Company
- Employee Benefits
- Human Resources
- Benefits Administration
- Benefits Enrollment
- Health Insurance
- Decision Support
- HR Technology
- Insurance
- Employee Engagement
website: https://www.jellyvision.com/
---
