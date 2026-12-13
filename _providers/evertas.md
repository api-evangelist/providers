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
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/evertas/security/evertas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evertas-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evertas/llms/evertas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evertas-llms.txt
- group: company
  title: ''
  type: Website
  url: https://evertas.com/
- group: company
  title: ''
  type: About
  url: https://evertas.com/about/
- group: other
  title: ''
  type: Team
  url: https://evertas.com/about/
- group: company
  title: ''
  type: Blog
  url: https://evertas.com/news/
- group: company
  title: ''
  type: News
  url: https://evertas.com/news/
- group: operate
  title: ''
  type: FAQ
  url: https://evertas.com/faq/
- group: company
  title: ''
  type: Careers
  url: https://evertas.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://evertas.com/contact/
- group: operate
  title: ''
  type: Support
  url: https://evertas.com/contact/
- group: commercial
  title: ''
  type: Legal
  url: https://evertas.com/legal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evertas.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evertas.com/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Evertas-Inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evertas/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Evertas
- group: commercial
  href: https://artifacts.apis.io/evertas/terms/evertas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evertas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evertas/privacy/evertas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evertas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evertas/eligibility/evertas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evertas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evertas/ai-preferences/evertas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evertas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evertas/data-license/evertas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evertas-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Evertas is a Lloyd's-backed crypto and digital-asset insurance underwriter whose entire public web presence is a 117-page Hugo marketing site plus a Brokers Portal that is only a name/email form emailing back a secure document-upload link — policies are bound through appointed brokers, and no developer portal, API reference, SDK, or machine-readable contract exists on any resolving host.
  evidence:
  - status: 200
    url: https://evertas.com/sitemap.xml
  - status: 200
    url: https://evertas.com/portal/
  - status: 404
    url: https://evertas.com/openapi.json
  - status: 404
    url: https://evertas.com/llms.txt
  - status: 404
    url: https://evertas.com/.well-known/agent-card.json
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: Evertas is a digital-asset insurance underwriter and the first company dedicated exclusively to crypto insurance. Founded in 2017 as BlockRe by J. Gdanski and Raymond Zenkich and rebranded to Evertas in 2020, it underwrites cryptocurrency mining and AI-infrastructure hardware property, platform failure, crime/theft/loss, insider theft/loss, digital property, and directors-and-officers risk. Products are underwritten by certain underwriters at Lloyd's of London and other insurers, carry AM Best and Standard & Poor's creditworthiness ratings, and offer coverage limits up to $600 million per declaration. Policies are distributed exclusively through appointed brokers. Evertas operates a marketing and content site plus an email-gated broker document-upload portal; it publishes no public API, developer portal, SDK, or machine-readable specification.
image: https://evertas.com/img/evertas-logo.svg
layout: provider
modified: '2026-08-12'
name: Evertas
nav: Providers
network: true
overview: 'Evertas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Cryptocurrency, Digital Assets, and Risk Management.


  Evertas'' developer surface includes engineering blog, product news, FAQ, support, legal docs, and 17 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 16.6
      score: 7.0
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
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
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evertas/evertas-2026-09-02T145430.png
security:
- kind: domain-security
  name: Evertas Domain Security
  slug: evertas-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: evertas
tags:
- Company
- Insurance
- Cryptocurrency
- Digital Assets
- Risk Management
- Underwriting
- Financial Services
- Blockchain
website: https://evertas.com/
---
