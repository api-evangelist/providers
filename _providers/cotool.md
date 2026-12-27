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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.cotool.ai
- group: company
  title: ''
  type: About
  url: https://www.cotool.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.cotool.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cotool.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cotool.ai/license
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cotool-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/cotoolai
- group: auth
  href: https://artifacts.apis.io/cotool/security/cotool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cotool-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cotool/well-known/cotool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cotool-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cotool/llms/cotool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cotool-llms.txt
- group: other
  href: https://artifacts.apis.io/cotool/privacy/cotool-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cotool-privacy-policy.yml
created: '2026-07-17'
description: Cotool is an AI platform for the defensive security "blue team" — AI agents that scale detection, response, and threat hunting across an organization's security stack. Its three products, Detect, Respond, and Hunt, let teams author detections from natural-language descriptions, automate alert response and playbook execution with human-in-the-loop controls, and monitor threat intelligence for relevance and coverage gaps. Cotool's stated mission is to "scale defensive security with tokens," giving defenders machine-speed operational advantages instead of being limited by headcount, improving coverage and cutting mean-time-to-respond (MTTR). Cotool is a San Francisco company backed by Andreessen Horowitz (a16z), Y Combinator, WndrCo, and Homebrew. As of this profile it publishes a product and marketing site only — no public API, developer documentation, SDK, or MCP server was found.
image: https://www.cotool.ai/images/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.cotool.ai over HTTP; 3 tools listed.
  name: Cotool MCP Server
  slug: cotool
modified: '2026-07-18'
name: Cotool
nav: Providers
network: true
overview: 'Cotool is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Cybersecurity, Security Operations, and Threat Detection.


  Cotool''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 10.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cotool/cotool-2026-07-25T210501.png
security:
- kind: domain-security
  name: Cotool Domain Security
  slug: cotool-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cotool
tags:
- Company
- Artificial Intelligence
- Cybersecurity
- Security Operations
- Threat Detection
- Incident Response
- Threat Hunting
- Blue Team
- SOC Automation
website: https://www.cotool.ai
---
