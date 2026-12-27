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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Joe Speaking Agentic Access
  operation_count: 9
  slug: joespeaking-com-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: API endpoints used by the Joe Speaking web app, including simulator and authentication operations.
  name: Joe Speaking Public API
  slug: joe-speaking-public
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/joespeaking-com/agentic-access/joespeaking-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/joespeaking-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/joespeaking-com/rules/joespeaking-com-rules.yml
  title: ''
  type: Spectral
  url: rules/joespeaking-com-rules.yml
- group: design
  href: https://artifacts.apis.io/joespeaking-com/vocabulary/joespeaking-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/joespeaking-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/joespeaking-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/joespeaking-com/errors/joespeaking-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/joespeaking-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/joespeaking-com/conformance/joespeaking-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joespeaking-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/joespeaking-com/llms/joespeaking-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joespeaking-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/joespeaking-com/well-known/joespeaking-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joespeaking-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/joespeaking-com/hosts/joespeaking-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joespeaking-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/joespeaking-com/vendors/joespeaking-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joespeaking-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joespeaking.com/terms
- group: operate
  title: ''
  type: Support
  url: https://joespeaking.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joespeaking.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joespeaking.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lyc8503
- group: operate
  title: ''
  type: ChangeLog
  url: https://joespeaking.com/releases
- group: auth
  href: https://artifacts.apis.io/joespeaking-com/security/joespeaking-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joespeaking-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joespeaking.com/
created: '2026-11-13'
description: Joe Speaking provides AI-powered IELTS Speaking mock tests, offering focused practice with an AI examiner to help users build real fluency and achieve their target band scores. The platform delivers interactive speaking simulations, feedback, and personalized improvement plans, aiming to enhance language proficiency for test takers worldwide.
image: https://joespeaking.com/landing/og/home-en.jpg
layout: provider
modified: '2026-11-13'
name: Joe Speaking
nav: Providers
network: true
overview: 'Joe Speaking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Language Learning, IELTS, and Mock Tests.


  The Joe Speaking catalog on APIs.io includes 1 Spectral governance ruleset.


  Joe Speaking''s developer surface includes support, changelog, and 16 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Joe Speaking API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: joespeaking-com-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    base: 21.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 0.0
    developer_ergonomics: 6.4
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 20.9
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joespeaking-com/joespeaking-com-2026-12-08T221938.png
security:
- kind: domain-security
  name: Joe Speaking Domain Security
  slug: joespeaking-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: joespeaking-com-manage-simulator-session
  slug: joespeaking-com-manage-simulator-session
  url: https://artifacts.apis.io/joespeaking-com/skills/joespeaking-com-manage-simulator-session.md
slug: joespeaking-com
tags:
- Education
- Artificial Intelligence
- Language Learning
- IELTS
- Mock Tests
website: https://joespeaking.com/
---
