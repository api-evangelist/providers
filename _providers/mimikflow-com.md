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
    agent_skills: unknown
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mimikflow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mimikflow-com/llms/mimikflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mimikflow-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mimikflow-com/well-known/mimikflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mimikflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mimikflow-com/hosts/mimikflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mimikflow-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mimikflow-com/security/mimikflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimikflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mimikflow.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://mimikflow.com/api/mcp
  - status: 200
    url: https://mimikflow.com/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MimikFlow provides an AI‑driven prospecting platform that automates LinkedIn outreach, email and WhatsApp communication. The service discovers qualified leads, engages them with personalized messages, follows up automatically, and books meetings directly into users’ calendars. It offers tiered pricing, integrates with CRM tools, and includes a free trial without requiring a credit card. The platform emphasizes data privacy with a detailed privacy policy and GDPR compliance.
layout: provider
modified: '2026-11-18'
name: MimikFlow
nav: Providers
network: true
overview: MimikFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Lead Generation, Automation, and B2B.
random_paper: 13
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 6.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.4
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MimikFlow Domain Security
  slug: mimikflow-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mimikflow-com
tags:
- Artificial Intelligence
- Sales
- Lead Generation
- Automation
- B2B
website: https://mimikflow.com/
---
