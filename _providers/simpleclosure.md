---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/simpleclosure/security/simpleclosure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpleclosure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simpleclosure.com
- group: company
  title: ''
  type: Blog
  url: https://simpleclosure.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.simpleclosure.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simpleclosure
- group: start
  title: ''
  type: Login
  url: https://app.simpleclosure.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simpleclosure.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simpleclosure.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/simpleclosure/terms/simpleclosure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simpleclosure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simpleclosure/privacy/simpleclosure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simpleclosure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simpleclosure/eligibility/simpleclosure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simpleclosure-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/simpleclosure/ai-preferences/simpleclosure-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/simpleclosure-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/simpleclosure/data-license/simpleclosure-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/simpleclosure-data-license.yml
created: '2026-07-17'
description: SimpleClosure is a business-dissolution and wind-down platform for founders, startups, and business owners, positioning itself as "the shutdown standard." It guides a company through the full closure process end to end - from the first decision to wind down through the final state and federal filings - covering entity dissolution (Delaware corporations, LLCs, S-corps), final tax returns, creditor and vendor notifications, asset liquidation, distributions to stakeholders, and compliance obligations. The company offers software plus expert handling, with tailored solutions for lawyers, investors, and financial services firms managing portfolio-company or client wind-downs. SimpleClosure was named to Fast Company's Most Innovative Companies list and operates a customer application at app.simpleclosure.com. It is a services-and-software company rather than a developer API platform; as of this enrichment pass it publishes no public developer API, OpenAPI, or documentation surface.
image: https://images.ctfassets.net/tx0hc13c5c2c/5RJq2zenVL5RZJDf5LJpRf/5ed872b6bde79eac1e4ed4f2cecca6a2/simple-closure-open-graph.webp
layout: provider
modified: '2026-07-21'
name: Simpleclosure
nav: Providers
network: true
overview: 'Simpleclosure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Dissolution, Startup Shutdown, Wind Down, and Legal Tech.


  Simpleclosure''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 16.7
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simpleclosure/simpleclosure-2026-09-02T155537.png
security:
- kind: domain-security
  name: Simpleclosure Domain Security
  slug: simpleclosure-domain-security
  summary_line: TLSv1.3 · DMARC
slug: simpleclosure
tags:
- Company
- Business Dissolution
- Startup Shutdown
- Wind Down
- Legal Tech
- Fintech
- Compliance
website: https://simpleclosure.com
---
