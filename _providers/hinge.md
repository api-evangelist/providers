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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/hinge/security/hinge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hinge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hinge/security/hinge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hinge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hinge.co/
- group: other
  title: ''
  type: Mission
  url: https://hinge.co/mission
- group: other
  title: ''
  type: Labs
  url: https://hinge.co/labs
- group: company
  title: ''
  type: Newsroom
  url: https://hinge.co/newsroom
- group: auth
  title: ''
  type: TrustAndSafety
  url: https://hinge.co/trustandsafety
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hinge.co/privacy
- group: commercial
  title: ''
  type: Terms
  url: https://hinge.co/terms
- group: operate
  title: ''
  type: Support
  url: https://hingeapp.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Careers
  url: https://hinge.co/careers
- group: other
  title: ''
  type: Parent
  url: https://mtch.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hinge/
- group: commercial
  href: https://artifacts.apis.io/hinge/terms/hinge-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hinge-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hinge/privacy/hinge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hinge-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hinge/eligibility/hinge-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hinge-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hinge/ai-preferences/hinge-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hinge-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hinge/data-license/hinge-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hinge-data-license.yml
created: '2026-05-23'
description: Hinge is a relationship-oriented dating app owned by Match Group, marketed as "designed to be deleted" with a product focus on prompt-driven profiles and compatibility matching intended to drive actual dates rather than prolonged in-app engagement. Hinge Labs is the company's in-house research arm publishing data on dating behavior and outcomes. Hinge is a consumer mobile product; no public developer or partner API has been identified. This entry catalogs the company surface for the API Evangelist index.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hinge.png
layout: provider
modified: '2026-05-23'
name: Hinge
nav: Providers
network: true
overview: 'Hinge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dating, Relationships, Consumer App, Mobile, and Match Group.


  Hinge''s developer surface includes terms of service, support, and 16 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.8
    discoverability: 44.6
    operational_transparency: 9.5
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hinge/hinge-2026-06-20T182741.png
security:
- kind: domain-security
  name: Hinge Domain Security
  slug: hinge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hinge Vulnerability Disclosure
  slug: hinge-vulnerability-disclosure
  summary_line: Hackerone
slug: hinge
tags:
- Dating
- Relationships
- Consumer App
- Mobile
- Match Group
- Social
website: https://hinge.co/
---
