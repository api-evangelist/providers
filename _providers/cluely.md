---
access_model:
  confidence: low
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://cluely.com/blog
- group: company
  title: ''
  type: Website
  url: https://cluely.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cluely.com
- group: start
  title: ''
  type: Quickstart
  url: https://docs.cluely.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://cluely.com/pricing
- group: start
  title: ''
  type: Login
  url: https://v2.cluely.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cluely.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cluely.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://support.cluely.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cluely
- group: operate
  title: ''
  type: StatusPage
  url: https://cluely.trust.pagerduty.com/posts/dashboard/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cluely.com/changelog
- group: operate
  href: https://artifacts.apis.io/cluely/changelog/cluely-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cluely-changelog.yml
- group: build
  href: https://artifacts.apis.io/cluely/cli/cluely-cli.yml
  title: ''
  type: CLI
  url: cli/cluely-cli.yml
- group: build
  href: https://artifacts.apis.io/cluely/packages/cluely-packages.yml
  title: ''
  type: Packages
  url: packages/cluely-packages.yml
- group: agent
  href: https://artifacts.apis.io/cluely/llms/cluely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cluely-llms.txt
- group: auth
  href: https://artifacts.apis.io/cluely/authentication/cluely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cluely-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cluely/security/cluely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cluely-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cluely/security/cluely-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cluely-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://cluelyhq.notion.site/bugbounty
- group: commercial
  href: https://artifacts.apis.io/cluely/terms/cluely-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cluely-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cluely/privacy/cluely-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cluely-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cluely/eligibility/cluely-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cluely-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cluely/ai-preferences/cluely-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cluely-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cluely/data-license/cluely-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cluely-data-license.yml
created: '2026-07-17'
description: Cluely is an AI meeting assistant that listens to calls in real time, transcribes across 12+ languages, and surfaces instant notes, answers, and next steps through an on-screen overlay designed to stay undetectable during screen sharing. It works across Zoom, Microsoft Teams, and Google Meet, syncs with calendars, and offers enterprise capabilities such as CRM/ATS integration via Merge.dev, knowledge-base grounding, directory sync, role management, and call coaching with ROI reporting. Cluely ships desktop and mobile apps plus a first-party command-line interface for managing meeting sessions and transcripts from the terminal. Founded by Roy Lee, the company raised a Series A led by Andreessen Horowitz and is backed by Susa Ventures. There is no public REST API today; this profile captures the developer-facing surface Cluely does publish (CLI, changelog, llms.txt, bug bounty).
image: https://avatars.githubusercontent.com/u/202236240?v=4
layout: provider
modified: '2026-10-06'
name: Cluely
nav: Providers
network: true
overview: 'Cluely is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Meeting Assistant, Productivity, and Transcription.


  Cluely''s developer surface includes engineering blog, documentation, quickstart, pricing, support, changelog, CLI, and 18 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 29.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.27
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 47.6
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 30.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cluely/cluely-2026-07-25T205736.png
security:
- kind: authentication
  name: Cluely Authentication
  slug: cluely-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Cluely Domain Security
  slug: cluely-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cluely Vulnerability Disclosure
  slug: cluely-vulnerability-disclosure
  summary_line: contact published
slug: cluely
tags:
- Company
- Artificial Intelligence
- Meeting Assistant
- Productivity
- Transcription
- Speech Recognition
- Sales
- Real-Time
- Command Line Interface
website: https://cluely.com
---
