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
  score: 0.7
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/unotes-net/security/unotes-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unotes-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unotes-net/security/unotes-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unotes-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unotes.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.unotes.net/
- group: docs
  title: ''
  type: Documentation
  url: https://unotes.net/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://unotes.net/docs/getting-started
- group: start
  title: ''
  type: Login
  url: https://unotes.net/login?callbackUrl=/
- group: commercial
  title: ''
  type: Pricing
  url: https://unotes.net/docs/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unotes.net/privacy
- group: start
  title: ''
  type: SignUp
  url: https://unotes.net/signup?callbackUrl=/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unotes.net/
- group: operate
  title: ''
  type: Support
  url: https://unotes.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unotes.net/terms
created: '2026-11-27'
description: uNotes is a student study platform by Devino (Ottawa, Canada) that enables users to share and discover past exams, assignments, lab reports, and lecture notes. The service hosts over 1.7 million documents across many schools, offering AI-powered study tools such as chat-based document assistance, automated quiz and flashcard generation, and integration with Quizlet and Anki. Anyone can browse and search the library without an account, while registered users gain AI features and community interaction.
layout: provider
modified: '2026-11-27'
name: uNotes
nav: Providers
network: true
overview: 'uNotes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Study Tools, Community, and Documents.


  uNotes'' developer surface includes documentation, getting-started guide, pricing, signup flow, support, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 18.4
      score: 18.2
      weight: 0.15
    base: 22.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.62
  coverage:
    artifact_dirs: 3
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 35.7
    discoverability: 51.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: uNotes Domain Security
  slug: unotes-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: uNotes Vulnerability Disclosure
  slug: unotes-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unotes-net
tags:
- Education
- Artificial Intelligence
- Study Tools
- Community
- Documents
website: https://unotes.net/
---
