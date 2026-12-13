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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.peony.ink
- group: commercial
  title: ''
  type: Pricing
  url: https://www.peony.ink/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.peony.ink/signup
- group: docs
  title: ''
  type: Documentation
  url: https://www.peony.ink/docs
- group: company
  title: ''
  type: Blog
  url: https://www.peony.ink/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peony.ink/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.peony.ink/terms
- group: auth
  title: ''
  type: Compliance
  url: https://www.peony.ink/features/security
- group: auth
  href: https://artifacts.apis.io/peony/security/peony-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/peony-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/peony/security/peony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peony-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/peony/llms/peony-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peony-llms.txt
- group: commercial
  href: https://artifacts.apis.io/peony/terms/peony-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peony-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peony/privacy/peony-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peony-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peony/eligibility/peony-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peony-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peony/ai-preferences/peony-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peony-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/peony/data-license/peony-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peony-data-license.yml
created: '2026-07-17'
description: Peony is a virtual data room (VDR) platform for secure document sharing, page-level analytics, due diligence workflows, AI-powered Q&A, and legally binding e-signatures. Founded in 2021 by Deqian Jia and headquartered in San Francisco with a London office, Peony positions itself as a design-led, premium alternative to legacy VDR vendors such as DocSend, Datasite, Firmex, Digify, and Ideals. The platform offers NDA-gated access, dynamic viewer-identity watermarks, screenshot protection, granular permissions, custom-domain delivery, AI document extraction and redaction, and detailed audit logs. It is SOC 2 Type II certified and GDPR, CCPA, and HIPAA compliant, serving 5,900+ teams including YC startups, M&A advisors, and funds managing over $19.6B in assets.
image: https://www.peony.ink/og-image.jpg
layout: provider
modified: '2026-07-20'
name: Peony
nav: Providers
network: true
overview: 'Peony is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Data Room, Document Sharing, Due Diligence, and Mergers and Acquisitions.


  Peony''s developer surface includes pricing, signup flow, documentation, engineering blog, and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peony/peony-2026-09-02T151006.png
security:
- kind: domain-security
  name: Peony Domain Security
  slug: peony-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Peony Trust Center
  slug: peony-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HIPAA, GDPR, CCPA
slug: peony
tags:
- Company
- Virtual Data Room
- Document Sharing
- Due Diligence
- Mergers and Acquisitions
- Document Security
- E-Signature
- Software-as-a-Service
website: https://www.peony.ink
---
