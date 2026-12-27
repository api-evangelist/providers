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
  - finops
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Capterra Click Report API allows software vendors to programmatically retrieve historical click data from their Capterra pay-per-click (PPC) advertising campaigns. Vendors can access click metrics
  name: Capterra Click Report API
  slug: click-report-api
artifact_total: 7
common:
- group: other
  title: Gartner
  type: ParentCompany
  url: https://apis.io/providers/gartner/
- group: auth
  href: https://artifacts.apis.io/capterra/security/capterra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/capterra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/capterra/security/capterra-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/capterra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/capterra/security/capterra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capterra-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/capterra/well-known/capterra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capterra-well-known.yml
- group: auth
  href: https://artifacts.apis.io/capterra/well-known/capterra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capterra-security.txt
- group: agent
  href: https://artifacts.apis.io/capterra/llms/capterra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capterra-llms.txt
- group: auth
  href: https://artifacts.apis.io/capterra/authentication/capterra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capterra-authentication.yml
- group: design
  href: https://artifacts.apis.io/capterra/errors/capterra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/capterra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/capterra/conventions/capterra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/capterra-conventions.yml
- group: design
  href: https://artifacts.apis.io/capterra/lifecycle/capterra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/capterra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/capterra/conformance/capterra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capterra-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/capterra/plans/capterra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capterra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/capterra/rate-limits/capterra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/capterra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/capterra/finops/capterra-finops.yml
  title: ''
  type: FinOps
  url: finops/capterra-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capterra
- group: company
  title: ''
  type: Website
  url: https://www.capterra.com/
- group: start
  title: ''
  type: Portal
  url: https://www.capterra.com/vendors/
- group: start
  title: ''
  type: Login
  url: https://app.g2digitalmarkets.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.g2digitalmarkets.com/get-listed/start
- group: company
  title: ''
  type: Blog
  url: https://www.capterra.com/resources/
- group: docs
  title: ''
  type: Documentation
  url: https://www.capterra.com/legal/best-of-badges-methodologies_lessprioritymarkets/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.capterra.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PPC Terms
  url: https://www.capterra.com/legal/ppc-service-description/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.capterra.com/legal/privacy-policy/
- group: other
  title: ''
  type: G2 Digital Markets
  url: https://www.g2digitalmarkets.com/
- group: other
  title: ''
  type: X
  url: https://x.com/capterra
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/capterra
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Capterra
created: '2026-03-24'
description: Capterra is one of the largest software review and comparison marketplaces, helping business buyers discover, research, and select software across hundreds of categories through verified user reviews, feature comparisons, and pricing information. Founded in 1999 and acquired by Gartner in 2015, Capterra was sold to G2 alongside its sister sites GetApp and Software Advice in a deal that closed on 2026-02-05, and the three properties now operate as G2 Digital Markets — the vendor console has moved to app.g2digitalmarkets.com. For participating software vendors the properties run a pay-per-click lead-generation program, and the Capterra Click Report API lets those vendors programmatically retrieve historical click performance data across all mapped accounts. The API is credential-gated and its reference is published only inside the authenticated vendor console.
finops:
- has_sources: false
  method: generated
  name: Capterra Finops
  primary_unit: request
  service_category: API
  slug: capterra-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/capterra.png
layout: provider
modified: '2026-08-12'
name: Capterra
nav: Providers
network: true
overview: 'Capterra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, B2B, Click Reporting, G2 Digital Markets, and Gartner Digital Markets.


  Capterra''s developer surface includes authentication, developer portal, signup flow, engineering blog, documentation, and 24 more developer resources.'
plans:
- name: Capterra Plans Pricing
  plan_count: 0
  slug: capterra-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Capterra Rate Limits
  slug: capterra-rate-limits
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 22.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 14.3
  previous_composite: 24.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Capterra Authentication
  slug: capterra-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Capterra Domain Security
  slug: capterra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Capterra Vulnerability Disclosure
  slug: capterra-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: capterra
tags:
- Advertising
- B2B
- Click Reporting
- G2 Digital Markets
- Gartner Digital Markets
- Lead Generation
- Marketplace
- PPC
- Software Advice
- Software Comparison
- Software Reviews
website: https://www.capterra.com/
---
