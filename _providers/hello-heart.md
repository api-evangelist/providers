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
  url: https://www.helloheart.com/post/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.helloheart.com
- group: company
  title: ''
  type: About
  url: https://www.helloheart.com/about/company
- group: company
  title: ''
  type: Careers
  url: https://www.helloheart.com/about/careers
- group: company
  title: ''
  type: Blog
  url: https://www.helloheart.com/about/blog
- group: operate
  title: ''
  type: Support
  url: https://support.helloheart.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://join.helloheart.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helloheart.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helloheart.com/privacy-notice
- group: auth
  title: ''
  type: Compliance
  url: https://www.helloheart.com/security
- group: auth
  href: https://artifacts.apis.io/hello-heart/security/hello-heart-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hello-heart-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hello-heart/security/hello-heart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hello-heart-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hello-heart/terms/hello-heart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hello-heart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hello-heart/privacy/hello-heart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hello-heart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hello-heart/compliance/hello-heart-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hello-heart-compliance.yml
- group: other
  href: https://artifacts.apis.io/hello-heart/eligibility/hello-heart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hello-heart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hello-heart/ai-preferences/hello-heart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hello-heart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hello-heart/data-license/hello-heart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hello-heart-data-license.yml
created: '2026-07-17'
description: Hello Heart is a digital health company that combines a mobile app, connected blood-pressure monitors, a smart pill box, and the Nia AI assistant (trained on ACC/AHA guidelines) to help people proactively manage cardiovascular health. Sold primarily to employers, health plans, unions, and public-sector benefits programs as a covered heart-health benefit, the platform pairs self-monitoring with clinically-grounded, "safe AI" coaching to lower blood pressure and reduce cardiac risk. Hello Heart is HITRUST CSF certified, SOC 2 Type 2 audited, NIST CSF aligned, and HIPAA compliant, with data encrypted in transit and at rest and stored within U.S. borders. It exposes no public developer API; this profile captures the company's public identity, security, and compliance posture.
image: https://cdn.prod.website-files.com/64cad0eb87ec6044a0027bf1/65c518db03b5cb5358f0883d_HH-HeartSymbol-red-webclip.png
layout: provider
modified: '2026-10-06'
name: Hello Heart
nav: Providers
network: true
overview: 'Hello Heart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Cardiovascular, and Blood Pressure.


  Hello Heart''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hello-heart/hello-heart-2026-07-25T220931.png
security:
- kind: domain-security
  name: Hello Heart Domain Security
  slug: hello-heart-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Hello Heart Trust Center
  slug: hello-heart-trust-center
  summary_line: SOC 2 Type 2, HITRUST CSF, NIST CSF, HIPAA
slug: hello-heart
tags:
- Company
- Healthcare
- Digital Health
- Cardiovascular
- Blood Pressure
- Hypertension
- Remote Patient Monitoring
- Health AI
- Employer Benefits
website: https://www.helloheart.com
---
