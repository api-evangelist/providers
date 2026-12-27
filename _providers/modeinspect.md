---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/modeinspect/plans/modeinspect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modeinspect-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://modeinspect.com/blog/feed.xml
- group: company
  title: ''
  type: Website
  url: https://modeinspect.com/
- group: company
  title: ''
  type: About
  url: https://modeinspect.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://modeinspect.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://modeinspect.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://go.modeinspect.com/beta
- group: start
  title: ''
  type: Login
  url: https://app.modeinspect.com
- group: operate
  title: Community
  type: Support
  url: https://go.modeinspect.com/community
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modeinspect.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modeinspect.com/privacy-policy
- group: auth
  title: Security & SOC 2 compliance
  type: Compliance
  url: https://modeinspect.com/security
- group: auth
  href: https://artifacts.apis.io/modeinspect/security/modeinspect-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/modeinspect-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/modeinspect/security/modeinspect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modeinspect-domain-security.yml
- group: company
  title: ''
  type: Twitter
  url: https://x.com/modeinspect
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/modeinspect
- group: commercial
  href: https://artifacts.apis.io/modeinspect/terms/modeinspect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modeinspect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modeinspect/privacy/modeinspect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modeinspect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modeinspect/compliance/modeinspect-compliance.yml
  title: ''
  type: Attestations
  url: compliance/modeinspect-compliance.yml
- group: other
  href: https://artifacts.apis.io/modeinspect/eligibility/modeinspect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modeinspect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modeinspect/ai-preferences/modeinspect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modeinspect-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/modeinspect/data-license/modeinspect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modeinspect-data-license.yml
created: '2026-07-17'
description: Modeinspect (operated by Acreom Inc.) is an AI-native design tool that runs inside your codebase. Branded "Mode", it turns a product's real code into editable canvas frames so design engineers can shape production-grade UI on a visual canvas using the actual shipping components, design tokens, live data, breakpoints, and interaction states, then explore variants with AI and hand off pixel-perfect changes as a merge-ready pull request rather than throwaway mockups. The product is in early access / private beta. Surfaced as a portfolio company of Partech and profiled in the API Evangelist network; enriched 2026-07-20. No public developer API, OpenAPI, docs portal, or SDK surface was found at this stage.
image: https://modeinspect.com/image/og/og-image.png
layout: provider
modified: '2026-10-06'
name: Modeinspect
nav: Providers
network: true
overview: 'Modeinspect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Design, Developer Tools, and Design Engineering.


  Modeinspect''s developer surface includes pricing, engineering blog, signup flow, support, and 18 more developer resources.'
plans:
- name: Modeinspect Plans Pricing
  plan_count: 3
  slug: modeinspect-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 25.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 25.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modeinspect/modeinspect-2026-08-07T183920.png
security:
- kind: domain-security
  name: Modeinspect Domain Security
  slug: modeinspect-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Modeinspect Trust Center
  slug: modeinspect-trust-center
  summary_line: SOC 2
slug: modeinspect
tags:
- Company
- Applicative Saas
- Design
- Developer Tools
- Design Engineering
- Artificial Intelligence
- Design to Code
- UI Design
- Prototyping
website: https://modeinspect.com/
---
