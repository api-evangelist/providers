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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/bettrails-com/security/bettrails-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bettrails-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bettrails-com/llms/bettrails-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bettrails-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bettrails-com/mcp/bettrails-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bettrails-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bettrails-com/well-known/bettrails-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bettrails-com-security.txt
- group: agent
  href: https://artifacts.apis.io/bettrails-com/well-known/bettrails-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bettrails-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bettrails-com/hosts/bettrails-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bettrails-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bettrails.com/terms.php
- group: start
  title: ''
  type: SignUp
  url: https://bettrails.com/signup-free.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bettrails.com/privacy.php
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bettrails
- group: auth
  href: https://artifacts.apis.io/bettrails-com/security/bettrails-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bettrails-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bettrails-com/security/bettrails-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bettrails-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bettrails.com/
- group: commercial
  href: https://artifacts.apis.io/bettrails-com/terms/bettrails-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bettrails-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bettrails-com/privacy/bettrails-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bettrails-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bettrails-com/eligibility/bettrails-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bettrails-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bettrails-com/ai-preferences/bettrails-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bettrails-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bettrails-com/data-license/bettrails-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bettrails-com-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Bettrails provides only a public website with analytics data and no public API documentation.
  evidence:
  - status: 200
    url: https://bettrails.com
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: Bettrails is an independent eSports analytics laboratory offering real‑time data, ELO ratings, and predictive models across multiple virtual football leagues, League of Legends, Dota 2, CS2, VALORANT, and NBA 2K. It provides minute‑by‑minute statistics, head‑to‑head comparisons, and confidence‑weighted forecasts for competitive gaming enthusiasts and analysts.
image: https://bettrails.com/og-cover-es.png
layout: provider
mcp_servers:
- description: Remote MCP server at bettrails.com.
  name: Bettrails MCP Server
  slug: bettrails-com-mcp-yml
modified: '2026-11-02'
name: Bettrails
nav: Providers
network: true
overview: 'Bettrails is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Esports, Analytics, Real-Time Data, and Gaming.


  Bettrails'' developer surface includes signup flow and 17 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bettrails Domain Security
  slug: bettrails-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bettrails Vulnerability Disclosure
  slug: bettrails-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: alert-link
  slug: bettrails-com-alert-link
  url: https://artifacts.apis.io/bettrails-com/skills/bettrails-com-alert-link.md
- name: esoccer-head-to-head
  slug: bettrails-com-esoccer-head-to-head
  url: https://artifacts.apis.io/bettrails-com/skills/bettrails-com-esoccer-head-to-head.md
- name: esoccer-player
  slug: bettrails-com-esoccer-player
  url: https://artifacts.apis.io/bettrails-com/skills/bettrails-com-esoccer-player.md
- name: read-page
  slug: bettrails-com-read-page
  url: https://artifacts.apis.io/bettrails-com/skills/bettrails-com-read-page.md
- name: read-page
  slug: bettrails-com-read_page
  url: https://artifacts.apis.io/bettrails-com/skills/bettrails-com-read_page.md
- name: search
  slug: bettrails-com-search
  url: https://artifacts.apis.io/bettrails-com/skills/bettrails-com-search.md
slug: bettrails-com
tags:
- Company
- Esports
- Analytics
- Real-Time Data
- Gaming
website: https://bettrails.com/
---
