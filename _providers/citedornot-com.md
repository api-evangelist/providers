---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/citedornot-com/plans/citedornot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citedornot-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/citedornot-com/security/citedornot-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/citedornot-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/citedornot-com/conformance/citedornot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citedornot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citedornot-com/llms/citedornot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citedornot-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/citedornot-com/well-known/citedornot-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/citedornot-com-security.txt
- group: agent
  href: https://artifacts.apis.io/citedornot-com/well-known/citedornot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citedornot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/citedornot-com/hosts/citedornot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/citedornot-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://citedornot.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://citedornot.com/guides/generative-engine-optimization
- group: auth
  href: https://artifacts.apis.io/citedornot-com/security/citedornot-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/citedornot-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/citedornot-com/security/citedornot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citedornot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citedornot.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://citedornot.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citedornot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citedornot.com/privacy
- group: commercial
  href: https://artifacts.apis.io/citedornot-com/terms/citedornot-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citedornot-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citedornot-com/privacy/citedornot-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citedornot-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citedornot-com/eligibility/citedornot-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citedornot-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citedornot-com/ai-preferences/citedornot-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citedornot-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/citedornot-com/data-license/citedornot-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citedornot-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: The site provides marketing pages but no public API documentation or machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://citedornot.com/guides/generative-engine-optimization
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: CitedOrNot provides an AI visibility tool that helps brands understand how AI systems reference them across search engines and large language models. By analyzing AI-generated answers, the platform identifies competitor mentions, gaps in AI knowledge, and actionable insights to improve brand presence in AI outputs. Users can add competitor keywords, track changes over time, and receive recommendations to enhance AI visibility, ensuring their brand is accurately represented in AI-driven content.
image: https://citedornot.com/og-image.png
layout: provider
modified: '2026-11-03'
name: CitedOrNot
nav: Providers
network: true
overview: 'CitedOrNot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Brands, Analytics, and Visibility.


  CitedOrNot''s developer surface includes documentation, pricing, and 18 more developer resources.'
plans:
- name: CitedOrNot Plans Pricing
  plan_count: 3
  slug: citedornot-com-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    base: 27.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.18
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citedornot-com/citedornot-com-2026-12-08T200110.png
security:
- kind: domain-security
  name: CitedOrNot Domain Security
  slug: citedornot-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: CitedOrNot Vulnerability Disclosure
  slug: citedornot-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: citedornot-com
tags:
- Artificial Intelligence
- Marketing
- Brands
- Analytics
- Visibility
website: https://citedornot.com/
---
