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
  url: https://brainly.com
- group: commercial
  title: ''
  type: Pricing
  url: https://brainly.com/app/brainlyplus
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.brainly.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brainly.com/pages/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brainly.com/pages/privacy_policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brainly
- group: auth
  href: https://artifacts.apis.io/brainly/well-known/brainly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainly-security.txt
- group: agent
  href: https://artifacts.apis.io/brainly/well-known/brainly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brainly-well-known.yml
- group: auth
  href: https://artifacts.apis.io/brainly/security/brainly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brainly/security/brainly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brainly-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://brainly.com/responsible-disclosure-program
- group: commercial
  href: https://artifacts.apis.io/brainly/terms/brainly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brainly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brainly/privacy/brainly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brainly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brainly/eligibility/brainly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brainly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brainly/ai-preferences/brainly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brainly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brainly/data-license/brainly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brainly-data-license.yml
created: '2026-07-17'
description: Brainly is an education technology company founded in 2009 in Krakow, Poland (originally Zadane.pl) and now headquartered in New York City. It operates the world's largest online learning and homework-help community, a gamified, crowdsourced social-learning network where students, parents, and teachers ask and answer academic questions with verified answers from peers, educators, and Brainly's proprietary AI. As of 2025 the platform serves over 350 million monthly users across roughly 35 countries and has evolved from a community Q&A product into an agentic AI Learning Companion spanning homework help, AI tutoring, test prep, and classroom participation. Brainly is a consumer subscription business (Brainly Plus); it publishes no official public developer API — this profile captures its public web, security, and policy surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brainly.png
layout: provider
modified: '2026-07-18'
name: Brainly
nav: Providers
network: true
overview: 'Brainly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, EdTech, and Learning.


  Brainly''s developer surface includes pricing and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brainly/brainly-2026-10-11T183613.png
security:
- kind: domain-security
  name: Brainly Domain Security
  slug: brainly-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Brainly Vulnerability Disclosure
  slug: brainly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brainly
tags:
- Company
- Consumer
- Education
- EdTech
- Learning
- Homework Help
- AI Tutor
- Community
website: https://brainly.com
---
