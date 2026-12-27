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
api_count: 1
apis:
- description: Identity Intelligence API provides access to verified breach records and identity risk data.
  name: Identity Intelligence API
  slug: identity-intelligence-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/constellaintelligence/llms/constellaintelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/constellaintelligence-llms.txt
- group: other
  href: https://artifacts.apis.io/constellaintelligence/hosts/constellaintelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/constellaintelligence-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://constella.ai/news/
- group: auth
  href: https://artifacts.apis.io/constellaintelligence/security/constellaintelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constellaintelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://constella.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://constella.ai/data/developer-portal/
- group: docs
  title: ''
  type: Documentation
  url: https://constella.ai/data/developer-portal/
- group: docs
  title: ''
  type: APIReference
  url: https://constella.ai/data/intelligence-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://constella.ai/data/use-cases-api/
- group: operate
  title: ''
  type: Support
  url: https://constella.ai/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://constella.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://constella.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://constella.ai/blog/website-privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/constellaintelligence/terms/constellaintelligence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/constellaintelligence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/constellaintelligence/privacy/constellaintelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/constellaintelligence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/constellaintelligence/eligibility/constellaintelligence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/constellaintelligence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/constellaintelligence/ai-preferences/constellaintelligence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/constellaintelligence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/constellaintelligence/data-license/constellaintelligence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/constellaintelligence-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://constella.ai/mcp
  - status: 200
    url: https://constella.ai
  - status: 403
    url: https://equityzen.com/company/constellaintelligence
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Constella provides identity risk intelligence and dark web monitoring through high‑velocity APIs. It aggregates verified breach data, compromised credentials, and other identity signals from surface, deep, and dark web sources. The platform offers real‑time threat data via a secure API endpoint, enabling organizations to detect account takeover, session hijacking, ransomware precursors, and other identity‑based attacks. Constella serves enterprises, fintech, law‑enforcement, and security teams with curated, de‑duplicated data, extensive coverage of over 1 trillion records, and flexible integration options for risk modeling and investigative workflows.
image: https://constella.ai/wp-content/uploads/ConstellaNewSite.png
layout: provider
modified: '2026-10-10'
name: Constellaintelligence
nav: Providers
network: true
overview: 'Constellaintelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Data, and Security.


  Constellaintelligence''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 13 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 20.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.94
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 19.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/constellaintelligence/constellaintelligence-2026-11-03T125146.png
security:
- kind: domain-security
  name: Constellaintelligence Domain Security
  slug: constellaintelligence-domain-security
  summary_line: TLSv1.3 · DMARC
slug: constellaintelligence
tags:
- Company
- Identity
- Data
- Security
website: https://constella.ai
---
