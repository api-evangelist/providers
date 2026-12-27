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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://payna.com/blog
- group: auth
  href: https://artifacts.apis.io/payna/security/payna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payna.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payna.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payna.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@payna.com
- group: commercial
  href: https://artifacts.apis.io/payna/terms/payna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payna/privacy/payna-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payna-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payna/eligibility/payna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/payna/ai-preferences/payna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/payna-ai-preferences.yml
created: '2026-07-17'
description: Payna is a compliance operating system for financial licensing that automates applications, renewals, maintenance, and monitoring across all 50 US states and jurisdictions. It tracks state statutes, NMLS procedures, and FinCEN requirements in real time, calculates filing deadlines backward from due dates, scores compliance posture against state examiner playbooks, automates document pre-fill and e-signature, and maintains a timestamped, queryable audit trail for examinations. Payna serves regulated financial sectors including money transmission, lending, mortgage, cryptocurrency/VASP, debt collection, loan origination, and insurance. It is a Y Combinator (W26) company; no public developer API is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payna.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.payna.com over HTTP.
  name: Payna MCP Server
  slug: payna
modified: '2026-10-06'
name: Payna
nav: Providers
network: true
overview: 'Payna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, RegTech, Financial Services, and Licensing.


  Payna''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payna/payna-2026-08-07T191646.png
security:
- kind: domain-security
  name: Payna Domain Security
  slug: payna-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payna
tags:
- Company
- Compliance
- RegTech
- Financial Services
- Licensing
- Money Transmission
- Lending
- Insurance
website: https://payna.com/
---
