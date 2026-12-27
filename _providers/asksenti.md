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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/asksenti/plans/asksenti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asksenti-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/asksenti/security/asksenti-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/asksenti-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/asksenti/security/asksenti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asksenti-domain-security.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sentisum.com/
- group: design
  href: https://artifacts.apis.io/asksenti/conformance/asksenti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asksenti-conformance.yml
- group: operate
  href: https://artifacts.apis.io/asksenti/changelog/asksenti-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/asksenti-changelog.yml
- group: agent
  href: https://artifacts.apis.io/asksenti/llms/asksenti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asksenti-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://sentisum.com/security
- group: company
  title: ''
  type: Blog
  url: https://sentisum.com/resources/collections
- group: commercial
  title: ''
  type: Pricing
  url: https://sentisum.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sentisum.com/free-trial
- group: operate
  title: ''
  type: Support
  url: https://sentisum.com/about/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sentisum.com/about/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sentisum.com/about/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://sentisum.com
- group: commercial
  href: https://artifacts.apis.io/asksenti/terms/asksenti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asksenti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asksenti/privacy/asksenti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asksenti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asksenti/compliance/asksenti-compliance.yml
  title: ''
  type: Attestations
  url: compliance/asksenti-compliance.yml
created: '2026-07-17'
description: AskSenti (SentiSum) is an AI-native customer experience (CX) intelligence platform that reads every customer conversation across support, survey, and social channels through its "Kyo" AI engine, identifies what is breaking and why, quantifies the dollar impact, and flags churn before it costs revenue. It ships three agents — an Early Warning Agent for real-time anomaly detection, an Insights Agent for root-cause analysis and dollar-impact quantification, and a Quality Agent for conversation scoring and CSAT prediction — over Unified Signals that consolidate the voice of the customer. Delivered as hosted SaaS with 100+ inbound integrations (Zendesk, Freshdesk, Intercom, Salesforce, and more); it is SOC 2 Type 2 and GDPR compliant. Backed by 500 Global. No public developer API is published today.
image: https://cdn.prod.website-files.com/5ec6a200fe35e26d96b4cb04/68f0d75f98b7319de2d6b373_og-sentisum.png
layout: provider
modified: '2026-07-18'
name: AskSenti
nav: Providers
network: true
overview: 'AskSenti is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CX Intelligence, Customer Experience, Voice of Customer, and Sentiment Analysis.


  AskSenti''s developer surface includes changelog, engineering blog, pricing, signup flow, support, and 13 more developer resources.'
plans:
- name: AskSenti Plans Pricing
  plan_count: 6
  slug: asksenti-plans-pricing
random_paper: 26
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 29.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 31.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asksenti/asksenti-2026-07-25T201426.png
security:
- kind: domain-security
  name: AskSenti Domain Security
  slug: asksenti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AskSenti Trust Center
  slug: asksenti-trust-center
  summary_line: SOC 2
slug: asksenti
tags:
- Company
- CX Intelligence
- Customer Experience
- Voice of Customer
- Sentiment Analysis
- Customer Service
- Analytics
- Artificial Intelligence
- Software-as-a-Service
website: https://sentisum.com
---
