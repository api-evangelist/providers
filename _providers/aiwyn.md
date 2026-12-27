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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aiwyn.ai/resources/feed/
- group: company
  title: ''
  type: Website
  url: https://www.aiwyn.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.clientsupport.aiwyn.ai/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aiwyn.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aiwyn.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.aiwyn.ai/resources/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.aiwyn.ai/release-notes/
- group: start
  title: ''
  type: Login
  url: https://merchant.aiwyn.ai/login
- group: agent
  href: https://artifacts.apis.io/aiwyn/llms/aiwyn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiwyn-llms.txt
- group: auth
  href: https://artifacts.apis.io/aiwyn/security/aiwyn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiwyn-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aiwyn/terms/aiwyn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiwyn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiwyn/privacy/aiwyn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiwyn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiwyn/eligibility/aiwyn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiwyn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aiwyn/data-license/aiwyn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiwyn-data-license.yml
created: '2026-07-17'
description: Aiwyn is a practice-automation platform built for modern accounting and CPA firms, unifying payments, practice management, client experience, and tax into a single relationship-centered system. Aiwyn Payments automates invoicing, card and ACH collection, and reconciliation; Aiwyn Practice covers time, billing, project management and resource planning; Aiwyn Experience delivers a unified client portal for engagement letters and secure document exchange; and Aiwyn Tax adds AI-assisted tax preparation. The company serves 800+ firms and raised $113M from KKR and Bessemer Venture Partners. This profile was surfaced as a Bessemer portfolio company; Aiwyn publishes no public developer API, OpenAPI, or SDK surface at this time, so enrichment is limited to identity, its published llms.txt, and probed domain security.
image: https://www.aiwyn.ai/wp-content/uploads/2025/04/cropped-Aiwyn-Favicon-2-192x192.png
layout: provider
modified: '2026-10-06'
name: Aiwyn
nav: Providers
network: true
overview: 'Aiwyn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Accounting, Fintech, and Payments.


  Aiwyn''s developer surface includes support, engineering blog, release notes, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 19.5
      score: 9.2
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.33
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiwyn/aiwyn-2026-07-25T195456.png
security:
- kind: domain-security
  name: Aiwyn Domain Security
  slug: aiwyn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiwyn
tags:
- Company
- Artificial Intelligence
- Accounting
- Fintech
- Payments
- Practice Management
- Tax
- CPA Firms
- Software-as-a-Service
- Client Experience
website: https://www.aiwyn.ai/
---
