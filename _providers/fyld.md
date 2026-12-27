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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://fyld.ai/resources/rss.xml
- group: auth
  href: https://artifacts.apis.io/fyld/security/fyld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fyld-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fyld/security/fyld-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fyld-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://fyld.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.fyld.ai/en
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.fyld.ai/en
- group: company
  title: ''
  type: Blog
  url: https://fyld.ai/resources
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fyld.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fyld.ai/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/fyld/terms/fyld-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fyld-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fyld/privacy/fyld-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fyld-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fyld/compliance/fyld-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fyld-compliance.yml
- group: other
  href: https://artifacts.apis.io/fyld/eligibility/fyld-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fyld-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fyld/ai-preferences/fyld-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fyld-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fyld/data-license/fyld-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fyld-data-license.yml
created: '2026-07-17'
description: FYLD is an AI-native frontline intelligence platform for the global critical-infrastructure sector, turning field-operations data into real-time, structured intelligence for utilities, energy, and heavy-civils operators. Its products include the FYLD Platform for work execution, FYLD Control Room for remote supervision, and FYLD ShowMe for customer self-service reporting, serving managers, fieldworkers, contractors, and civil engineers via web and mobile (iOS and Android) apps. FYLD is a Partech portfolio company. As of this profile FYLD publishes no public developer API, SDKs, or developer portal; integration is delivered through partnerships such as Procore, and this record captures its public identity, security, and trust surface.
image: https://fyld.ai/hubfs/FYLD%20Website%20-%20Featured%20Image.png
layout: provider
modified: '2026-10-06'
name: FYLD
nav: Providers
network: true
overview: 'FYLD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Industrial, Energy & Iot, Field Operations, Utilities, and Energy.


  FYLD''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 13.2
      score: 12.2
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.59
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fyld/fyld-2026-07-25T215349.png
security:
- kind: domain-security
  name: FYLD Domain Security
  slug: fyld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FYLD Trust Center
  slug: fyld-trust-center
  summary_line: trust center published
slug: fyld
tags:
- Company
- Industrial, Energy & Iot
- Field Operations
- Utilities
- Energy
- Construction
- Artificial Intelligence
- Frontline Intelligence
- Infrastructure
- Safety
website: https://fyld.ai/
---
