---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 5.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer API for Meeting.ai providing endpoints for meeting transcription, summarization, and integration.
  name: Meeting.ai API
  slug: meetingai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/meeting-ai/plans/meeting-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meeting-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/meeting-ai/cli/meeting-ai-cli.yml
  title: ''
  type: CLI
  url: cli/meeting-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/meeting-ai/conformance/meeting-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meeting-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meeting-ai/llms/meeting-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meeting-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/meeting-ai/hosts/meeting-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meeting-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/meeting-ai/vendors/meeting-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meeting-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meeting.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meeting.ai/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meeting-ai
- group: docs
  title: ''
  type: Documentation
  url: https://meeting.ai/en/docs
- group: company
  title: ''
  type: Blog
  url: https://meeting.ai/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://meeting.ai/en/docs/getting-started/what-is-meeting-ai
- group: auth
  href: https://artifacts.apis.io/meeting-ai/security/meeting-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meeting-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meeting.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meeting-ai/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meeting-ai/memo-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meeting-ai/memo-openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meeting-ai/memo-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meeting-ai/memo-grok-bot-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/meeting-ai/memo-cursor-plugin
coverage:
  checked: '2026-11-18'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://meeting.ai/en/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Meeting.ai provides AI-powered note‑taking and summarization for Zoom, Google Meet, Microsoft Teams and in‑person meetings. It automatically generates transcripts, meeting minutes and actionable items, helping teams capture key information and streamline follow‑up. The service offers real‑time AI assistance, searchable archives, and integrations with popular collaboration tools, aiming to boost productivity and reduce manual note‑taking effort.
image: https://meeting.ai/og/default-en.png?v=20260827-meadow-no-possessive
layout: provider
modified: '2026-11-18'
name: Meeting.ai
nav: Providers
network: true
overview: 'Meeting.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Meeting, Transcription, and Summarization.


  Meeting.ai''s developer surface includes CLI, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: Meeting.ai Plans Pricing
  plan_count: 3
  slug: meeting-ai-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 25.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.4
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meeting-ai/meeting-ai-2026-12-08T230634.png
security:
- kind: domain-security
  name: Meeting.ai Domain Security
  slug: meeting-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meeting-ai
tags:
- Artificial Intelligence
- Productivity
- Meeting
- Transcription
- Summarization
website: https://meeting.ai/
---
