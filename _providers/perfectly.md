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
  href: https://artifacts.apis.io/perfectly/security/perfectly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfectly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perfectly.so/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perfectly.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perfectly.so/privacy
- group: start
  title: ''
  type: SignUp
  url: https://form.typeform.com/to/vA2iSSoy
- group: commercial
  href: https://artifacts.apis.io/perfectly/terms/perfectly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/perfectly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/perfectly/privacy/perfectly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perfectly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/perfectly/eligibility/perfectly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/perfectly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/perfectly/ai-preferences/perfectly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/perfectly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/perfectly/data-license/perfectly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/perfectly-data-license.yml
created: '2026-07-17'
description: Perfectly is an AI-native recruiting platform (Y Combinator W2026) that automates the hiring process end to end, from candidate sourcing and outreach through screening and qualification. Its employer-facing AI recruiting agent, Paul, sources, engages, and qualifies candidates to help startups fill roles in days rather than weeks, delivered as an AI-native recruiting agency paired with a forward-deployed recruiter for onboarding and configuration. Its job-seeker agent, Parker, is an AI career super-connector on iMessage and WhatsApp that helps candidates find relevant industry contacts and craft personalized outreach before roles are publicly posted. Founded by former ML scientists and engineers from Meta and TikTok, Perfectly operates as a chat- and agent-delivered hiring service rather than a public developer API; no public API, developer portal, SDK, or specification surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perfectly.png
layout: provider
modified: '2026-07-20'
name: Perfectly
nav: Providers
network: true
overview: 'Perfectly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Talent Acquisition, and AI Agents.


  Perfectly''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 18.8
      score: 10.7
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.13
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perfectly/perfectly-2026-09-02T151047.png
security:
- kind: domain-security
  name: Perfectly Domain Security
  slug: perfectly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perfectly
tags:
- Company
- Recruiting
- Hiring
- Talent Acquisition
- AI Agents
- Human Resources
- Sourcing
- Job Search
website: https://www.perfectly.so/
---
