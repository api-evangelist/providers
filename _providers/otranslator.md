---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/otranslator/plans/otranslator-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/otranslator-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/otranslator/authentication/otranslator-authentication.yml
  title: ''
  type: Authentication
  url: authentication/otranslator-authentication.yml
- group: agent
  href: https://artifacts.apis.io/otranslator/llms/otranslator-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otranslator-llms.txt
- group: other
  href: https://artifacts.apis.io/otranslator/hosts/otranslator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otranslator-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otranslator.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otranslator.com/en/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://otranslator.com/en/developer/hub
- group: auth
  href: https://artifacts.apis.io/otranslator/security/otranslator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otranslator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otranslator.com/
- group: docs
  title: ''
  type: Documentation
  url: https://otranslator.com/en/developer/v1
- group: commercial
  title: ''
  type: Pricing
  url: https://otranslator.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://otranslator.com/en/blog
- group: operate
  title: ''
  type: Contact
  url: https://otranslator.com/en/contact-business
coverage:
  checked: '2026-12-05'
  detail: Documentation pages are HTML without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://otranslator.com/en/developer/v1
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: O.Translator provides an online document translation service that preserves the original layout of PDFs, Word documents, PowerPoint presentations, EPUBs, and over 40 other file formats. Users can upload files for translation, define custom terminology, and retrieve translated outputs via a RESTful API. The platform supports professional scenarios such as academic paper translation, comic book conversion, video subtitle generation, and audio transcription, offering AI‑enhanced quality and flexible rule‑based customization.
image: https://otranslator.com/images/og-o-translator.png
layout: provider
modified: '2026-12-05'
name: O.Translator
nav: Providers
network: true
overview: 'O.Translator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Document Translation, PDF Translation, Academic Translation, Comic Translation, and Subtitle Translation.


  O.Translator''s developer surface includes authentication, documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: O.Translator Plans Pricing
  plan_count: 3
  slug: otranslator-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 18.4
      score: 13.7
      weight: 0.15
    base: 22.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: O.Translator Authentication
  slug: otranslator-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: O.Translator Domain Security
  slug: otranslator-domain-security
  summary_line: TLSv1.3
slug: otranslator
tags:
- Document Translation
- PDF Translation
- Academic Translation
- Comic Translation
- Subtitle Translation
- Translation API
website: https://otranslator.com/
---
