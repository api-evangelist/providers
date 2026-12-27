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
  type: Website
  url: https://www.doctronic.ai
- group: company
  title: ''
  type: Blog
  url: https://www.doctronic.ai/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.doctronic.ai/resource-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doctronic.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doctronic.ai/terms-of-service/
- group: auth
  href: https://artifacts.apis.io/doctronic/well-known/doctronic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doctronic-security.txt
- group: agent
  href: https://artifacts.apis.io/doctronic/well-known/doctronic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doctronic-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.doctronic.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/doctronic/security/doctronic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doctronic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doctronic/security/doctronic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doctronic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/doctronic/terms/doctronic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doctronic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doctronic/privacy/doctronic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doctronic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doctronic/eligibility/doctronic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doctronic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doctronic/ai-preferences/doctronic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doctronic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/doctronic/data-license/doctronic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doctronic-data-license.yml
created: '2026-07-17'
description: 'Doctronic is a consumer telemedicine platform that pairs an AI doctor with licensed physicians for anonymous, low-cost health care. Users describe their symptoms to an AI assistant that performs a free symptom assessment and health consultation, then can escalate to a real doctor for a video visit ($39/visit), prescription refills, lab orders, and follow-up care. Positioned as "Free. Anonymous. Built by doctors," the product is direct-to-consumer web and mobile rather than a developer platform: it publishes no public API, SDK, or developer documentation. The only public machine-readable surface is an RFC 9116 security.txt with a coordinated vulnerability-disclosure policy. Backed by Lightspeed Venture Partners and Union Square Ventures.'
image: https://www.doctronic.ai/opengraph-image
layout: provider
modified: '2026-07-18'
name: Doctronic
nav: Providers
network: true
overview: 'Doctronic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Telehealth, Artificial Intelligence, and Healthcare.


  Doctronic''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 12.1
      score: 17.5
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doctronic/doctronic-2026-07-25T212228.png
security:
- kind: domain-security
  name: Doctronic Domain Security
  slug: doctronic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Doctronic Vulnerability Disclosure
  slug: doctronic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: doctronic
tags:
- Company
- Health
- Telehealth
- Artificial Intelligence
- Healthcare
- Digital Health
- Consumer
website: https://www.doctronic.ai
---
