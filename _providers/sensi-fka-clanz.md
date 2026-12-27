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
  href: https://artifacts.apis.io/sensi-fka-clanz/security/sensi-fka-clanz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensi-fka-clanz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sensi.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.sensi.ai/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sensi.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sensi.ai/website-terms-and-conditions/
- group: start
  title: ''
  type: Login
  url: https://app.sensi.ai
- group: commercial
  href: https://artifacts.apis.io/sensi-fka-clanz/terms/sensi-fka-clanz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sensi-fka-clanz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sensi-fka-clanz/privacy/sensi-fka-clanz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sensi-fka-clanz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sensi-fka-clanz/eligibility/sensi-fka-clanz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sensi-fka-clanz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sensi-fka-clanz/ai-preferences/sensi-fka-clanz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sensi-fka-clanz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sensi-fka-clanz/data-license/sensi-fka-clanz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sensi-fka-clanz-data-license.yml
created: '2026-07-17'
description: Sensi.ai (formerly Clanz) is a home-care technology company whose 24/7 Care Copilot is an AI platform for senior home-care agencies. Using ambient audio sensing and a set of AI agents (Care, Growth, and Ops), Sensi gives care providers a holistic view of seniors' physical, emotional, and cognitive needs to support aging in place and proactive intervention when no caregiver is present. The company markets reduced hospitalizations, revenue growth, and operational efficiency for agencies. Sensi is backed by Insight Partners. No public developer API, documentation, or well-known discovery surface was found during enrichment; the customer application lives at app.sensi.ai.
image: https://www.sensi.ai/wp-content/uploads/2025/03/opengraph_sensi.jpg
layout: provider
modified: '2026-07-21'
name: Sensi (fka Clanz)
nav: Providers
network: true
overview: 'Sensi (fka Clanz) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, Senior Care, and Aging in Place.


  Sensi (fka Clanz)''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sensi-fka-clanz/sensi-fka-clanz-2026-09-02T154906.png
security:
- kind: domain-security
  name: Sensi (fka Clanz) Domain Security
  slug: sensi-fka-clanz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sensi-fka-clanz
tags:
- Company
- Healthcare
- Home Care
- Senior Care
- Aging in Place
- Artificial Intelligence
- Remote Monitoring
- Elder Care
website: https://www.sensi.ai/
---
