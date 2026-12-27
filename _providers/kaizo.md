---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/kaizo/plans/kaizo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaizo-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kaizo.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kaizo.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://kaizo.com/
- group: operate
  title: ''
  type: Support
  url: https://support.kaizo.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://kaizo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://kaizo.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://kaizo.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kaizo.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaizo.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kaizo-com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.kaizo.com
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kaizo.com
- group: auth
  href: https://artifacts.apis.io/kaizo/security/kaizo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaizo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kaizo/terms/kaizo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kaizo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kaizo/privacy/kaizo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaizo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kaizo/compliance/kaizo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kaizo-compliance.yml
- group: other
  href: https://artifacts.apis.io/kaizo/eligibility/kaizo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kaizo-eligibility.yml
created: '2026-07-17'
description: Kaizo is an AI-powered quality assurance, coaching, and performance management platform for customer support teams working in Zendesk and Salesforce. Its AutoQA engine automatically scores 100% of support conversations in real time, analyzing sentiment and empathy, generating conversation summaries, surfacing escalation risks, and turning support data into performance insights. AI coaching builds data-driven improvement roadmaps for agents, while dashboards and reporting help support leaders compare team and individual outcomes. Kaizo delivers its product primarily as native apps for the Zendesk Marketplace and Salesforce AppExchange rather than as a public developer API. The company is SOC 2 certified, ISO 27001 certified, GDPR compliant, and continuously monitored by Secureframe. Surfaced as a portfolio company of Partech and added to the API Evangelist network for enrichment.
image: https://avatars.githubusercontent.com/u/62805475?v=4
layout: provider
modified: '2026-10-06'
name: Kaizo
nav: Providers
network: true
overview: 'Kaizo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quality Assurance, Customer Service, Contact Center, and Performance Management.


  Kaizo''s developer surface includes engineering blog, support, pricing, and 15 more developer resources.'
plans:
- name: Kaizo Plans Pricing
  plan_count: 3
  slug: kaizo-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 22.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaizo/kaizo-2026-07-25T223426.png
security:
- kind: domain-security
  name: Kaizo Domain Security
  slug: kaizo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kaizo Trust Center
  slug: kaizo-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: kaizo
tags:
- Company
- Quality Assurance
- Customer Service
- Contact Center
- Performance Management
- Artificial Intelligence
- Zendesk
- Salesforce
website: https://kaizo.com/
---
