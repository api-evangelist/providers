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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/psylaris/well-known/psylaris-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/psylaris-help-security.txt
- group: agent
  href: https://artifacts.apis.io/psylaris/llms/psylaris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/psylaris-llms.txt
- group: agent
  href: https://artifacts.apis.io/psylaris/well-known/psylaris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/psylaris-well-known.yml
- group: other
  href: https://artifacts.apis.io/psylaris/hosts/psylaris-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/psylaris-hosts.yml
- group: other
  href: https://artifacts.apis.io/psylaris/vendors/psylaris-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/psylaris-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.psylaris.com/
- group: auth
  href: https://artifacts.apis.io/psylaris/security/psylaris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/psylaris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.psylaris.com/
- group: operate
  title: ''
  type: Support
  url: https://help.psylaris.com/nl/
- group: company
  title: ''
  type: Blog
  url: https://psylaris.com/en/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://psylaris.com/en/general-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://psylaris.com/en/privacy-policy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://psylaris.com/en/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/psylaris
coverage:
  checked: '2026-12-23'
  detail: Psylaris's site (psylaris.com, WordPress) and its Intercom help center (help.psylaris.com) document VR therapy products for clinicians and no API; no contract answered on psylaris.com, www.psylaris.com or help.psylaris.com, and its GitHub org holds only forks. The only machine surface is an undocumented MCP endpoint on the WordPress site, which needs OAuth.
  evidence:
  - status: 200
    url: https://www.psylaris.com/
  - status: 200
    url: https://help.psylaris.com/nl/
  - status: 401
    url: https://psylaris.com/wp-json/mcp/mcp-oauth-server
  - status: 200
    url: https://psylaris.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Psylaris is the brand of EMDR-VR B.V., based in Maastricht, the Netherlands. It builds virtual reality software and online tools for mental healthcare: Psylaris Care, a CE-certified VR headset solution for therapists with modules for EMDR-VR, EMDR-Plus, VR exposure therapy (VRET), 360-degree video and relaxation, and EMDR-Remote, browser-based software for delivering EMDR therapy remotely. It is backed by Y Combinator. Psylaris publishes no developer program, public API or SDK. Its website does serve an llms.txt index and an OAuth-gated MCP endpoint on its WordPress site.'
layout: provider
mcp_servers:
- description: Psylaris's WordPress website (psylaris.com) advertises an OAuth-protected MCP resource at https://psylaris.com/wp-json/mcp/mcp-oauth-server through an RFC 9728 protected-resource document (scopes_supp
  name: Psylaris MCP server
  slug: psylaris-mcp-server
modified: '2026-12-23'
name: Psylaris
nav: Providers
network: true
overview: 'Psylaris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Virtual Reality, Healthcare, and EMDR.


  Psylaris'' developer surface includes documentation, support, engineering blog, and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 65.0
    operational_transparency: 14.3
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Psylaris Domain Security
  slug: psylaris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: psylaris
tags:
- Company
- Mental Health
- Virtual Reality
- Healthcare
- EMDR
- Therapy
- Digital Health
website: https://www.psylaris.com/
---
