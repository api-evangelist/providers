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
  url: http://www.fictiv.com
- group: company
  title: ''
  type: Blog
  url: https://www.fictiv.com/articles
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fictiv.com/articles/fictiv-release-notes
- group: operate
  title: ''
  type: Support
  url: https://www.fictiv.com/help-center
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fictiv
- group: start
  title: ''
  type: SignUp
  url: https://www.fictiv.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.fictiv.com/users/sign_in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fictiv.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fictiv.com/privacy
- group: agent
  href: https://artifacts.apis.io/fictiv/llms/fictiv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fictiv-llms.txt
- group: auth
  href: https://artifacts.apis.io/fictiv/security/fictiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fictiv-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fictiv/terms/fictiv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fictiv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fictiv/privacy/fictiv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fictiv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fictiv/eligibility/fictiv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fictiv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fictiv/ai-preferences/fictiv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fictiv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fictiv/data-license/fictiv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fictiv-data-license.yml
created: '2026-07-17'
description: Fictiv is a digital manufacturing and supply chain platform that connects engineering and hardware teams with a vetted global network of manufacturers to source custom mechanical parts. It provides instant online quoting, automated design-for-manufacturability (DFM) analysis, and end-to-end order visibility across CNC machining, injection molding, 3D printing, sheet metal, urethane casting, and compression molding — from rapid prototyping through full-scale production. Now part of MISUMI, Fictiv operates a quote-to-order web platform at app.fictiv.com; it does not currently publish a public developer API.
image: https://www.fictiv.com/wp-content/uploads/2025/03/fictiv.jpg
layout: provider
modified: '2026-07-19'
name: Fictiv
nav: Providers
network: true
overview: 'Fictiv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Manufacturing, Digital Manufacturing, and Supply Chain.


  Fictiv''s developer surface includes engineering blog, changelog, support, signup flow, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.11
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
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fictiv/fictiv-2026-07-25T214408.png
security:
- kind: domain-security
  name: Fictiv Domain Security
  slug: fictiv-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fictiv
tags:
- Company
- Hardware
- Manufacturing
- Digital Manufacturing
- Supply Chain
- CNC Machining
- 3D Printing
- Injection Molding
- Sourcing
- Prototyping
website: http://www.fictiv.com
---
