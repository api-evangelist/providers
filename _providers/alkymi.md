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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Alkymi exposes a developer-friendly REST API with full event-based webhook support for ingesting, transforming, and delivering extracted private markets data. API access and reference documentation ar
  name: Alkymi REST API
  slug: alkymi-rest-api
artifact_total: 4
asyncapis:
- description: ''
  name: Alkymi Webhooks
  slug: alkymi-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.alkymi.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alkymi.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alkymi.io
- group: company
  title: ''
  type: Blog
  url: https://www.alkymi.io/resources/blog
- group: auth
  title: ''
  type: Security
  url: https://www.alkymi.io/enterprise-platform/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.alkymi.io/enterprise-platform/security
- group: auth
  href: https://artifacts.apis.io/alkymi/security/alkymi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alkymi-trust-center.yml
- group: design
  href: https://artifacts.apis.io/alkymi/conformance/alkymi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alkymi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/alkymi/security/alkymi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alkymi-domain-security.yml
- group: design
  href: https://artifacts.apis.io/alkymi/asyncapi/alkymi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alkymi-webhooks.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.alkymi.io
- group: start
  title: ''
  type: Login
  url: https://app.alkymi.io
- group: operate
  title: ''
  type: Support
  url: https://www.alkymi.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alkymi.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alkymi.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/alkymi/terms/alkymi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alkymi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alkymi/privacy/alkymi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alkymi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alkymi/compliance/alkymi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alkymi-compliance.yml
- group: other
  href: https://artifacts.apis.io/alkymi/eligibility/alkymi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alkymi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alkymi/ai-preferences/alkymi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alkymi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alkymi/data-license/alkymi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alkymi-data-license.yml
created: '2026-07-17'
description: Alkymi is an enterprise AI platform for private markets data that uses secure large language models to extract and transform unstructured investment and financial documents into standardized, actionable datasets. The platform ingests capital notices, quarterly reports, financial statements, CIMs, loan agreements, and brokerage statements, then delivers structured data to downstream systems in real time. Product lines include Alkymi Alts, Alkymi Private Credit, Data Inbox, and Patterns. Alkymi exposes a developer-friendly REST API with event-based webhook support, email integrations, and user-triggered import/export, and integrates with SimCorp, Snowflake, Salesforce, FINBOURNE, Zapier, and Groq. It is backed by Canaan Partners.
image: https://alkymi-website.transforms.svdcdn.com/production/New-Social-Sharing-SEO-1x.png?w=1400&h=1400&auto=compress%2Cformat&fit=clip&dm=1724087718&s=c3c96d6bcdb8e45cae1dd3dcb3f2975a
layout: provider
modified: '2026-07-17'
name: Alkymi
nav: Providers
network: true
overview: 'Alkymi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Private Markets, Document Processing, and Data Extraction.


  The Alkymi catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Alkymi''s developer surface includes documentation, engineering blog, signup flow, support, and 17 more developer resources.'
random_paper: 7
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 33.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 33.9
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alkymi/alkymi-2026-07-25T195636.png
security:
- kind: domain-security
  name: Alkymi Domain Security
  slug: alkymi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Alkymi Trust Center
  slug: alkymi-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, GDPR
slug: alkymi
tags:
- Company
- Financial Services
- Private Markets
- Document Processing
- Data Extraction
- Artificial Intelligence
- Alternative Investments
- Webhook
website: https://www.alkymi.io
---
