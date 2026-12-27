---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API exposing occupancy and space-utilization insights across sites, buildings, floors, zones, and groups. Available to customers with an active contract; authenticated with OAuth 2.0 client cr
  name: InnerSpace API v2
  slug: innerspace-api-v2
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.innerspace.io/rss.xml
- group: company
  title: ''
  type: Website
  url: https://innerspace.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.innerspace.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.innerspace.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.innerspace.io/api-reference-v2
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.innerspace.io/master
- group: auth
  href: https://artifacts.apis.io/innerspace/authentication/innerspace-authentication.yml
  title: ''
  type: Authentication
  url: authentication/innerspace-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.innerspace.io
- group: commercial
  title: ''
  type: Pricing
  url: https://innerspace.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://innerspace.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innerspace.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://innerspace.io/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://innerspace.io/trust
- group: auth
  title: ''
  type: Compliance
  url: https://innerspace.io/trust
- group: auth
  title: ''
  type: Security
  url: https://www.innerspace.io/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/innerspace/security/innerspace-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/innerspace-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/innerspace/llms/innerspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innerspace-llms.txt
- group: design
  href: https://artifacts.apis.io/innerspace/conventions/innerspace-conventions.yml
  title: ''
  type: Conventions
  url: conventions/innerspace-conventions.yml
- group: design
  href: https://artifacts.apis.io/innerspace/errors/innerspace-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/innerspace-problem-types.yml
- group: design
  href: https://artifacts.apis.io/innerspace/lifecycle/innerspace-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/innerspace-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/innerspace/lifecycle/innerspace-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/innerspace-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/innerspace/conformance/innerspace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/innerspace-conformance.yml
- group: design
  href: https://artifacts.apis.io/innerspace/data-model/innerspace-data-model.yml
  title: ''
  type: DataModel
  url: data-model/innerspace-data-model.yml
- group: auth
  href: https://artifacts.apis.io/innerspace/security/innerspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innerspace-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/innerspace/security/innerspace-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/innerspace-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/innerspace/mcp/innerspace-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/innerspace-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/innerspace/terms/innerspace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/innerspace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/innerspace/privacy/innerspace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/innerspace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/innerspace/compliance/innerspace-compliance.yml
  title: ''
  type: Attestations
  url: compliance/innerspace-compliance.yml
- group: other
  href: https://artifacts.apis.io/innerspace/eligibility/innerspace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/innerspace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/innerspace/ai-preferences/innerspace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/innerspace-ai-preferences.yml
created: '2026-07-17'
description: InnerSpace (InnerSpace Technologies Inc.) is a workplace analytics company that measures how physical space is used by leveraging a building's existing Wi-Fi infrastructure rather than dedicated occupancy sensors. Its patented Predictive Hyperbolic Location Fingerprinting (PHLF) technology locates and counts people to within roughly four feet to reveal occupancy, movement, and space-utilization patterns across sites, buildings, floors, and zones. The InnerSpace platform serves hybrid-workplace management, real-estate portfolio optimization, higher-education, and employee-experience use cases for enterprises including Microsoft, KPMG, Indeed, and LinkedIn. A GraphQL API (v2) at api.innerspace.io exposes building, zone, site, floor, group, and insights data to customers with active contracts, authenticated via an OAuth 2.0 client-credentials exchange that returns a session token.
image: https://innerspace.io/hubfs/favicon.ico
layout: provider
modified: '2026-10-06'
name: InnerSpace
nav: Providers
network: true
overview: 'InnerSpace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workplace Analytics, Occupancy, Space Utilization, and Real Estate.


  InnerSpace''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, pricing, support, and 24 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 33.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.97
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 37.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innerspace/innerspace-2026-07-25T222456.png
security:
- kind: authentication
  name: InnerSpace Authentication
  slug: innerspace-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: InnerSpace Domain Security
  slug: innerspace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: InnerSpace Vulnerability Disclosure
  slug: innerspace-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: InnerSpace Trust Center
  slug: innerspace-trust-center
  summary_line: SOC 2, ISO 27001
slug: innerspace
tags:
- Company
- Workplace Analytics
- Occupancy
- Space Utilization
- Real Estate
- Wi-Fi Location
- Building Insights
- GraphQL
- Hybrid Workplace
- PropTech
website: https://innerspace.io
---
