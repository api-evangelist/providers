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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/dandy/security/dandy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dandy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meetdandy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.meetdandy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meetdandy.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.meetdandy.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://practice.meetdandy.com/
- group: operate
  title: ''
  type: Support
  url: https://www.meetdandy.com/get-in-touch/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.meetdandy.com/learning-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meetdandy.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meetdandy.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/dandy/llms/dandy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dandy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dandy/terms/dandy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dandy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dandy/privacy/dandy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dandy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dandy/eligibility/dandy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dandy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dandy/ai-preferences/dandy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dandy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dandy/data-license/dandy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dandy-data-license.yml
created: '2026-07-17'
description: Dandy is a digital dental lab platform for dentists, dental practices, and dental service organizations (DSOs). It combines intraoral scanner hardware, cloud-based case management software, and in-house dental lab manufacturing into a single scan-to-lab workflow. Dentists capture digital impressions with a Dandy intraoral scanner, submit cases through Dandy software, collaborate in real time with lab technicians via chat, video, and chairside scan review, and receive finished restorations manufactured by Dandy. Product lines include crowns, bridges, implants, clear aligners, retainers, dentures, night guards, splints, and sleep apnea devices. Dandy positions itself as an AI-powered digital dental lab modernizing restorative and orthodontic dentistry. It was surfaced as a portfolio company of General Catalyst and added to the API Evangelist network; the company publishes an agent-facing llms.txt and ai-index.json but does not currently expose a public developer API.
image: https://logo.clearbit.com/meetdandy.com
layout: provider
modified: '2026-07-18'
name: Dandy
nav: Providers
network: true
overview: 'Dandy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Digital Dentistry, Dental Lab, and Healthcare.


  Dandy''s developer surface includes engineering blog, pricing, signup flow, support, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dandy/dandy-2026-07-25T211158.png
security:
- kind: domain-security
  name: Dandy Domain Security
  slug: dandy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dandy
tags:
- Company
- Dental
- Digital Dentistry
- Dental Lab
- Healthcare
- Health Tech
- Intraoral Scanners
- Orthodontics
- Manufacturing
- DSO
website: https://www.meetdandy.com/
---
