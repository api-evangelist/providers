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
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.4
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/apptierlist-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/apptierlist-com/security/apptierlist-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/apptierlist-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/apptierlist-com/mcp/apptierlist-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apptierlist-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/apptierlist-com/well-known/apptierlist-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apptierlist-com-security.txt
- group: agent
  href: https://artifacts.apis.io/apptierlist-com/well-known/apptierlist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apptierlist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/apptierlist-com/hosts/apptierlist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apptierlist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/apptierlist-com/vendors/apptierlist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apptierlist-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://apptierlist.com/press/
- group: auth
  href: https://artifacts.apis.io/apptierlist-com/security/apptierlist-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apptierlist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apptierlist-com/security/apptierlist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apptierlist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apptierlist.com
- group: docs
  title: ''
  type: Documentation
  url: https://apptierlist.com/api/v1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apptierlist.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apptierlist.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://apptierlist.com/blog/
coverage:
  checked: '2026-11-21'
  detail: The site provides only app ranking content and has no developer API or documentation.
  evidence:
  - status: 200
    url: https://apptierlist.com
  reason: not-a-software-company
  state: none
created: '2026-11-21'
description: AppTierList provides an independent, crowdsourced ranking of iPhone apps by use case. Each app is placed in a tier (S‑F) based on public App Store signals such as ratings, download counts, regional rankings, and update recency. The service offers a public JSON API (https://apptierlist.com/api/v1) and OpenAPI spec, and supplies data under a credit‑required license. It is unaffiliated with Apple and does not sell rankings.
image: https://apptierlist.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at apptierlist.com.
  name: AppTierList MCP Server
  slug: apptierlist-com-mcp-yml
modified: '2026-11-21'
name: AppTierList
nav: Providers
network: true
overview: 'AppTierList is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, iOS, Application, Rankings, and Data.


  AppTierList''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 15.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.3
    discoverability: 70.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AppTierList Domain Security
  slug: apptierlist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AppTierList Vulnerability Disclosure
  slug: apptierlist-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apptierlist-com
tags:
- Company
- iOS
- Application
- Rankings
- Data
website: https://apptierlist.com
---
