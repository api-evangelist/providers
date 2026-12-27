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
- group: auth
  href: https://artifacts.apis.io/freed-ai/security/freed-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/freed-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/freed-ai/security/freed-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freed-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getfreed.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getfreed.ai/pricing
- group: auth
  title: ''
  type: Security
  url: https://www.getfreed.ai/security
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getfreed.ai
- group: build
  title: ''
  type: EHRIntegration
  url: https://www.getfreed.ai/integrations/ehr-integration
- group: other
  title: ''
  type: Specialty
  url: https://www.getfreed.ai/specialty/clinicians
- group: other
  title: ''
  type: Resources
  url: https://www.getfreed.ai/resources
- group: company
  title: ''
  type: Blog
  url: https://www.getfreed.ai/blog
- group: other
  title: ''
  type: FoundingStory
  url: https://www.getfreed.ai/blog/freed-founding-story
- group: operate
  title: ''
  type: Contact
  url: https://www.getfreed.ai/contact-us
- group: start
  title: ''
  type: Signup
  url: https://app.getfreed.ai/signup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freed-ai
- group: other
  href: https://artifacts.apis.io/freed-ai/compliance/freed-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/freed-ai-compliance.yml
created: '2026-05-24'
description: 'Freed is a San Francisco-based AI medical scribe and clinician assistant designed to reduce the documentation burden on healthcare providers. The product listens to patient visits and generates SOAP-style clinical notes, visit summaries, patient instructions, referral letters, and ICD-10 / CPT coding suggestions, then transfers the finalized note into the clinician''s EHR via a browser-resident agent. Freed was founded in 2023 by former Facebook engineers Erez Druk (CEO) and Andrey Bannikov (CTO) after Druk''s wife, a practicing family physician, experienced the daily toll of manual charting. The company is consumer self-serve: clinicians sign up for a 7-day free trial and then a monthly Starter, Core, Premier, or custom Groups plan with no enterprise sales required. As of 2025 Freed reported more than 20,000 paying clinician users and raised a $30M Series A led by Sequoia Capital, bringing total funding to $34M. The platform is HIPAA-compliant, SOC 2 Type II certified, and
  HITECH-ready; patient recordings are not stored. Rather than ship a traditional public REST API, Freed pursues an "anti-integration" model in which a Chrome-extension AI agent navigates any web-based EHR (Athena, Tebra, PracticeFusion, TherapyNotes, SimplePractice, Elation, AdvancedMD, Cerbo, and others) to place the finished note in the correct fields. There is no public developer API, SDK, or open-source release.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freed-ai.png
layout: provider
modified: '2026-05-24'
name: Freed
nav: Providers
network: true
overview: 'Freed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Scribe, Medical Scribe, Clinical Documentation, Ambient Clinical Intelligence, and Healthcare AI.


  Freed''s developer surface includes pricing, engineering blog, signup flow, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 12.1
      score: 10.9
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.96
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freed-ai/freed-ai-2026-06-20T181522.png
security:
- kind: domain-security
  name: Freed Domain Security
  slug: freed-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Freed Trust Center
  slug: freed-ai-trust-center
  summary_line: SOC 2, HIPAA
slug: freed-ai
tags:
- AI Scribe
- Medical Scribe
- Clinical Documentation
- Ambient Clinical Intelligence
- Healthcare AI
- SOAP Notes
- EHR Integration
- ICD-10 Coding
- CPT Coding
- HIPAA
- SOC 2
- Chrome Extension
- Clinician Productivity
- Consumer SaaS
website: https://www.getfreed.ai
---
