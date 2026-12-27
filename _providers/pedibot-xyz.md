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
- group: auth
  href: https://artifacts.apis.io/pedibot-xyz/security/pedibot-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pedibot-xyz-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/pedibot-xyz/llms/pedibot-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pedibot-xyz-llms.txt
- group: auth
  href: https://artifacts.apis.io/pedibot-xyz/well-known/pedibot-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pedibot-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/pedibot-xyz/well-known/pedibot-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pedibot-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/pedibot-xyz/hosts/pedibot-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pedibot-xyz-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pedibot.xyz/guides
- group: auth
  href: https://artifacts.apis.io/pedibot-xyz/security/pedibot-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pedibot-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pedibot-xyz/security/pedibot-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pedibot-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pedibot.xyz/
- group: operate
  title: ''
  type: Support
  url: https://pedibot.xyz/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nicolasbeca/pedibot
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pedibot.xyz/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pedibot.xyz/legal
coverage:
  detail: Guides page renders HTML via JavaScript, no machine‑readable API spec found.
  evidence:
  - status: 200
    url: https://pedibot.xyz/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PediBot provides general paediatric guidance sourced from official guidelines and health services. It offers tools such as emergency triage, dose calculators, growth charts, vaccination schedules, and symptom diaries across multiple languages. The service is free, ad‑free, and does not require accounts. All answers are backed by a catalogue of 1,039 documents from 27 organisations, with citations to original sources. PediBot is developed by a single individual, open‑source under AGPL‑3.0, and the data is public domain (CC0).
image: https://pedibot.xyz/og/en/home.jpg
layout: provider
modified: '2026-11-20'
name: PediBot
nav: Providers
network: true
overview: 'PediBot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Pediatrics, Open Source, Artificial Intelligence, and Tools.


  PediBot''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 12.1
      score: 14.9
      weight: 0.15
    base: 14.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PediBot Domain Security
  slug: pedibot-xyz-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: PediBot Vulnerability Disclosure
  slug: pedibot-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pedibot-xyz
tags:
- Health
- Pediatrics
- Open Source
- Artificial Intelligence
- Tools
website: https://pedibot.xyz/
---
