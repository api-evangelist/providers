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
    mcp_server: documented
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
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/textwithassistants-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/textwithassistants-com/llms/textwithassistants-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/textwithassistants-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/textwithassistants-com/mcp/textwithassistants-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/textwithassistants-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/textwithassistants-com/hosts/textwithassistants-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/textwithassistants-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/textwithassistants-com/vendors/textwithassistants-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/textwithassistants-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://textwithassistants.com/team
- group: auth
  href: https://artifacts.apis.io/textwithassistants-com/security/textwithassistants-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textwithassistants-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://textwithassistants.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://textwithassistants.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://textwithassistants.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://textwithassistants.com/faq
- group: docs
  title: ''
  type: Documentation
  url: https://textwithassistants.com/guides
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://textwithassistants.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Auto Units offers AutoMessage, an AI‑powered personal assistant platform that lets users interact with a variety of specialized assistants via text messaging. The service provides assistants for fitness, nutrition, career coaching, language practice, spiritual reflection, parenting, travel planning, mental health, and more. Users sign up with a phone number, receive verification, and can opt‑in to receive scheduled messages. AutoMessage emphasizes privacy, offering clear consent controls and a detailed privacy policy. The platform is built by Auto Units and is accessible through its web portal and mobile messaging integrations.
image: https://textwithassistants.com/share-card-silver-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at textwithassistants.com.
  name: Auto Units MCP Server
  slug: textwithassistants-com-mcp-yml
modified: '2026-11-25'
name: Auto Units
nav: Providers
network: true
overview: 'Auto Units is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Personal Assistant, Messaging, and Health.


  Auto Units'' developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 13.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.72
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.2
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Auto Units Domain Security
  slug: textwithassistants-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: auto-message
  slug: textwithassistants-com-auto-message
  url: https://artifacts.apis.io/textwithassistants-com/skills/textwithassistants-com-auto-message.md
slug: textwithassistants-com
tags:
- Company
- Artificial Intelligence
- Personal Assistant
- Messaging
- Health
website: https://textwithassistants.com/
---
