---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: company
  title: ''
  type: Blog
  url: https://www.shift-technology.com/resources/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.shift-technology.com/resources/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.shift-technology.com
- group: auth
  title: ''
  type: Security
  url: https://www.shift-technology.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.shift-technology.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shift-technology.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shift-technology.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.shift-technology.com/contact
- group: design
  href: https://artifacts.apis.io/shift-technology/conformance/shift-technology-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shift-technology-conformance.yml
- group: auth
  href: https://artifacts.apis.io/shift-technology/security/shift-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shift-technology-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.shift-technology.com/resources
- group: commercial
  href: https://artifacts.apis.io/shift-technology/terms/shift-technology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shift-technology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shift-technology/privacy/shift-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shift-technology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shift-technology/compliance/shift-technology-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shift-technology-compliance.yml
created: '2026-07-17'
description: Shift Technology is an insurance-focused artificial intelligence company that builds purpose-built AI agents automating critical insurance workflows, including claims processing and automation, fraud and financial-crime detection, coverage assessment, subrogation, and payment integrity. Founded in Paris and now operating globally, Shift serves 120+ insurance customers across more than 30 countries and has analyzed billions of policies, claims, and supporting documents. Shift deploys as cloud SaaS and integrates with insurer core systems through its technology, data, and service partner programs. The company does not publish a public developer API, OpenAPI specification, or self-service developer portal; integrations are delivered as enterprise engagements. This profile was surfaced as a venture-portfolio lead and enriched by the API Evangelist pipeline; the artifacts here capture the company's public security, compliance, and domain posture rather than a public API.
image: https://www.shift-technology.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Shift Technology
nav: Providers
network: true
overview: 'Shift Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Big Data, Insurance, Insurtech, and Fraud Prevention.


  Shift Technology''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 16.6
      score: 21.6
      weight: 0.15
    base: 16.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 17.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shift-technology/shift-technology-2026-09-02T155204.png
security:
- kind: domain-security
  name: Shift Technology Domain Security
  slug: shift-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shift-technology
tags:
- Company
- Big Data
- Insurance
- Insurtech
- Fraud Prevention
- Artificial Intelligence
- Claims Automation
- Financial Crime
website: https://www.shift-technology.com
---
