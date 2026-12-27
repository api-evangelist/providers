---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    mcp_registry_listing: hosted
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
  score: 6.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: secureIT Agentic Access
  operation_count: 1
  slug: secureit-icu-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Free email security checks API offering SPF, DKIM, DMARC, domain reputation and phishing simulations without registration.
  name: SecureIT API
  slug: secureit-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/secureit-icu/agentic-access/secureit-icu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/secureit-icu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/secureit-icu/rules/secureit-icu-rules.yml
  title: ''
  type: Spectral
  url: rules/secureit-icu-rules.yml
- group: agent
  href: https://artifacts.apis.io/secureit-icu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://secureit.icu/datenschutz
- group: design
  href: https://artifacts.apis.io/secureit-icu/conformance/secureit-icu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secureit-icu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/secureit-icu/llms/secureit-icu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secureit-icu-llms.txt
- group: build
  href: https://artifacts.apis.io/secureit-icu/mcp/secureit-icu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/secureit-icu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/secureit-icu/mcp/secureit-icu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/secureit-icu-mcp.yml
- group: auth
  href: https://artifacts.apis.io/secureit-icu/well-known/secureit-icu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secureit-icu-security.txt
- group: agent
  href: https://artifacts.apis.io/secureit-icu/well-known/secureit-icu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secureit-icu-well-known.yml
- group: other
  href: https://artifacts.apis.io/secureit-icu/hosts/secureit-icu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secureit-icu-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secureit.icu/datenschutz
- group: company
  title: ''
  type: Newsroom
  url: https://secureit.icu/news
- group: start
  title: ''
  type: Login
  url: https://secureit.icu/login
- group: company
  title: ''
  type: Blog
  url: https://secureit.icu/blog
- group: auth
  href: https://artifacts.apis.io/secureit-icu/security/secureit-icu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secureit-icu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secureit-icu/security/secureit-icu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secureit-icu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secureit.icu/
created: '2026-11-23'
description: SecureIT provides free, open REST API and MCP-Server for email security checks including SPF, DKIM, DMARC, domain reputation and phishing simulations. The service is GDPR‑compliant, hosted in Germany, and requires no registration or API key. Users are asked to credit SecureIT as the source when sharing results. Rate limit is 60 requests per minute per IP.
layout: provider
mcp_servers:
- description: Remote MCP server at secureit.icu.
  name: secureIT MCP Server
  slug: secureit-icu-mcp-yml
modified: '2026-11-23'
name: secureIT
nav: Providers
network: true
overview: 'secureIT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Phishing Training and Awareness.


  The secureIT catalog on APIs.io includes 1 Spectral governance ruleset.


  secureIT''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: secureIT API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: secureit-icu-rules
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 15.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.71
  coverage:
    artifact_dirs: 14
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.1
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: secureIT Domain Security
  slug: secureit-icu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: secureIT Vulnerability Disclosure
  slug: secureit-icu-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: secureit-icu-checks
  slug: secureit-icu-checks-skill
  url: https://artifacts.apis.io/secureit-icu/skills/secureit-icu-checks-skill.md
slug: secureit-icu
tags:
- Phishing Training
- Awareness
website: https://secureit.icu/
---
