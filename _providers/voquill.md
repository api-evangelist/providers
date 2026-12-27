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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/voquill/security/voquill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voquill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voquill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voquill.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.voquill.com/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://voquill.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voquill
- group: operate
  title: ''
  type: Support
  url: https://voquill.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://voquill.com/dictation/
- group: start
  title: ''
  type: SignUp
  url: https://app.voquill.com/
- group: other
  title: ''
  type: Download
  url: https://voquill.com/download/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voquill.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voquill.com/privacy/
- group: agent
  href: https://artifacts.apis.io/voquill/llms/voquill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voquill-llms.txt
- group: build
  href: https://artifacts.apis.io/voquill/packages/voquill-packages.yml
  title: ''
  type: Packages
  url: packages/voquill-packages.yml
- group: agent
  href: https://artifacts.apis.io/voquill/well-known/voquill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voquill-well-known.yml
- group: build
  href: https://artifacts.apis.io/voquill/cli/voquill-cli.yml
  title: ''
  type: CLI
  url: cli/voquill-cli.yml
- group: operate
  href: https://artifacts.apis.io/voquill/changelog/voquill-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voquill-changelog.yml
- group: agent
  href: https://artifacts.apis.io/voquill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/voquill/terms/voquill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voquill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voquill/privacy/voquill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voquill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voquill/eligibility/voquill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voquill-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/voquill/data-license/voquill-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voquill-data-license.yml
created: '2026-07-17'
description: Voquill is a Y Combinator-backed company building open-source, privacy-first AI voice interfaces. Its flagship product is a cross-platform AI voice dictation app (macOS, Windows, Linux, iOS, Android) that supports local on-device Whisper transcription, bring-your-own API keys, Voquill Cloud, and self-hosted / on-premise enterprise deployments with OIDC SSO, and the company also builds a realtime AI scribe for pathologists that turns voice dictation into signed-off pathology reports inside existing LIS/IMS systems. The desktop app, enterprise gateway, admin portal, mobile app, and CLI are all developed in the open under AGPLv3 at github.com/voquill/voquill; there is currently no public developer API.
image: https://avatars.githubusercontent.com/u/258637887?v=4
layout: provider
modified: '2026-07-21'
name: Voquill
nav: Providers
network: true
overview: 'Voquill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice, Dictation, Speech-to-Text, and Artificial Intelligence.


  Voquill''s developer surface includes documentation, getting-started guide, engineering blog, support, pricing, signup flow, CLI, and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 24.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 23.9
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voquill/voquill-2026-09-02T170235.png
security:
- kind: domain-security
  name: Voquill Domain Security
  slug: voquill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Voquill repository agent instructions (AGENTS.md)
  slug: voquill-agents
  url: https://artifacts.apis.io/voquill/skills/voquill-agents.md
slug: voquill
tags:
- Company
- Voice
- Dictation
- Speech-to-Text
- Artificial Intelligence
- Open Source
- Healthcare
- Pathology
- Productivity
website: https://voquill.com/
---
