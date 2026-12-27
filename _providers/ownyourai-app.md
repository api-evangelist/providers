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
    agent_card: conformant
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
  score: 6.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Own Your AI provides AI tools that run locally; the site does not expose a public API specification.
  name: Own Your AI API
  slug: own-your-ai-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ownyourai-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ownyourai-app/security/ownyourai-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ownyourai-app-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ownyourai-app/llms/ownyourai-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ownyourai-app-llms.txt
- group: other
  href: https://artifacts.apis.io/ownyourai-app/a2a/ownyourai-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ownyourai-app-a2a.yml
- group: other
  href: https://artifacts.apis.io/ownyourai-app/hosts/ownyourai-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ownyourai-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/ownyourai-app/vendors/ownyourai-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ownyourai-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ownyourai.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ownyourai.app/privacy
- group: auth
  href: https://artifacts.apis.io/ownyourai-app/security/ownyourai-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ownyourai-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ownyourai-app/security/ownyourai-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ownyourai-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ownyourai.app/
coverage:
  checked: '2026-11-20'
  detail: The provider's site offers no public OpenAPI, AsyncAPI, GraphQL, or MCP spec beyond a harvested MCP endpoint, and documentation pages are absent.
  evidence:
  - status: 200
    url: https://ownyourai.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Own Your AI provides a suite of powerful AI tools that users can install and run privately on their own computers. The platform offers tools such as voice transcription, document processing, and meeting notes generation, all designed to keep user data local and secure. Users can join a free membership to access the initial toolset, with optional paid membership for the full library. The service emphasizes privacy, offline capability, and independence from cloud-based AI services.
image: https://ownyourai.app/og/default.png
layout: provider
modified: '2026-11-20'
name: Own Your AI
nav: Providers
network: true
overview: Own Your AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Tools, Voice-to-Text, Private AI, Mac Software, and Founding Membership.
random_paper: 11
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 12.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Own Your AI Domain Security
  slug: ownyourai-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Own Your AI Vulnerability Disclosure
  slug: ownyourai-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: ownyourai-app
tags:
- AI Tools
- Voice-to-Text
- Private AI
- Mac Software
- Founding Membership
- Open‑source Packaging
website: https://ownyourai.app/
---
