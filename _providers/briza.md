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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/briza/security/briza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/briza-domain-security.yml
- group: build
  href: https://artifacts.apis.io/briza/packages/briza-packages.yml
  title: ''
  type: Packages
  url: packages/briza-packages.yml
- group: agent
  href: https://artifacts.apis.io/briza/llms/briza-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/briza-llms.txt
- group: company
  title: ''
  type: Website
  url: https://briza.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/briza-insurance
- group: company
  title: ''
  type: Blog
  url: https://briza.com/blog
- group: auth
  title: ''
  type: Security
  url: https://briza.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://briza.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://briza.com/privacy
- group: commercial
  href: https://artifacts.apis.io/briza/terms/briza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/briza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/briza/privacy/briza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/briza-privacy-policy.yml
created: '2026-07-17'
description: Briza helps insurance carriers stop losing premium to slow integrations and submission errors, treating carrier API reliability as a manufacturing discipline. A team of Six Sigma Black Belts, Briza applies Kaizen principles to API connectivity across commercial insurance, focusing on submission integrity and moving premium reliably between distributors and carriers. Briza is a 500 Global portfolio company. The team also maintains open-source developer libraries under the briza-insurance GitHub org, including illogical (a JSON DSL rules engine) and wegood (a validation library). Briza does not currently publish a public developer API or OpenAPI specification.
image: https://briza.com/og/briza-social-card.png
layout: provider
modified: '2026-07-18'
name: Briza
nav: Providers
network: true
overview: 'Briza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Commercial Insurance, Insurtech, and API Reliability.


  Briza''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 16.6
      score: 14.7
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.67
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/briza/briza-2026-07-25T203936.png
security:
- kind: domain-security
  name: Briza Domain Security
  slug: briza-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: briza
tags:
- Company
- Insurance
- Commercial Insurance
- Insurtech
- API Reliability
- Integration
- Open Source
- 500 Global
website: https://briza.com
---
