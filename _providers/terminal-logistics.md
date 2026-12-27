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
- group: company
  title: ''
  type: Website
  url: https://terminal-industries.com
- group: company
  title: ''
  type: Blog
  url: https://terminal-industries.com/resources/blogs
- group: operate
  title: ''
  type: Support
  url: https://terminal-industries.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terminal-industries.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terminal-industries.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://terminal-industries.com/system
- group: agent
  href: https://artifacts.apis.io/terminal-logistics/llms/terminal-logistics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terminal-logistics-llms.txt
- group: design
  href: https://artifacts.apis.io/terminal-logistics/lifecycle/terminal-logistics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terminal-logistics-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/terminal-logistics/security/terminal-logistics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terminal-logistics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/terminal-logistics/well-known/terminal-logistics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terminal-logistics-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/terminal-logistics/terms/terminal-logistics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terminal-logistics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terminal-logistics/privacy/terminal-logistics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terminal-logistics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terminal-logistics/eligibility/terminal-logistics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terminal-logistics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/terminal-logistics/ai-preferences/terminal-logistics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/terminal-logistics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/terminal-logistics/data-license/terminal-logistics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terminal-logistics-data-license.yml
created: '2026-07-17'
description: Terminal Industries (Terminal Logistics) is the company behind the Terminal Yard Operating System (YOS), an AI-native, fully-integrated platform for yard operations across logistics and supply chain. It unifies gate management, carrier risk assessment and driver ID, dispatch and spotter orchestration, yard visibility, load verification, carrier appointments, and end-to-end yard security from the gate to the dock, using computer vision and agentic AI. It serves third-party logistics, retail and grocery, consumer packaged goods, refrigerated warehousing, contract carriers, manufacturing facilities, and drop lots. Backed by 8vc. No public developer API is currently published; this profile captures the company's public web, security, and status surface.
image: https://a.storyblok.com/f/337048/1600x960/af6630c057/social-image.webp
layout: provider
modified: '2026-07-21'
name: Terminal Logistics
nav: Providers
network: true
overview: 'Terminal Logistics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Supply Chain, Yard Management, and Computer Vision.


  Terminal Logistics'' developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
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
    operational_transparency: 14.3
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terminal-logistics/terminal-logistics-2026-09-02T163140.png
security:
- kind: domain-security
  name: Terminal Logistics Domain Security
  slug: terminal-logistics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: terminal-logistics
tags:
- Company
- Logistics
- Supply Chain
- Yard Management
- Computer Vision
- Artificial Intelligence
- Yard Operating System
website: https://terminal-industries.com
---
