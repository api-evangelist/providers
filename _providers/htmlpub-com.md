---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: HTML Pub Agentic Access
  operation_count: 1
  slug: htmlpub-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Publish HTML pages to the web instantly via API.
  name: HTML Pub API
  slug: html-pub-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/htmlpub-com/agentic-access/htmlpub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/htmlpub-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/htmlpub-com/plans/htmlpub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/htmlpub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/htmlpub-com/rules/htmlpub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/htmlpub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/htmlpub-com/vocabulary/htmlpub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/htmlpub-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/htmlpub-com/changelog/htmlpub-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/htmlpub-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/htmlpub-com/conformance/htmlpub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/htmlpub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/htmlpub-com/llms/htmlpub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/htmlpub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/htmlpub-com/a2a/htmlpub-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/htmlpub-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/htmlpub-com/mcp/htmlpub-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/htmlpub-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/htmlpub-com/well-known/htmlpub-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/htmlpub-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/htmlpub-com/hosts/htmlpub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/htmlpub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/htmlpub-com/vendors/htmlpub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/htmlpub-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://htmlpub.com/auth/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://htmlpub.com/changelog
- group: auth
  href: https://artifacts.apis.io/htmlpub-com/security/htmlpub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/htmlpub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://htmlpub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://htmlpub.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://htmlpub.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://htmlpub.com/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://htmlpub.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://htmlpub.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://htmlpub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://htmlpub.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://htmlpub.com/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://htmlpub.com/openapi.json
  - status: null
    url: https://custom-pages.htmlpub.com/openapi.json
  - status: null
    url: https://staging.htmlpub.com/openapi.json
  - status: 401
    url: https://htmlpub.com/mcp
  - status: 401
    url: https://custom-pages.htmlpub.com/mcp
  - status: 401
    url: https://staging.htmlpub.com/mcp
  reason: partner-login
  state: gated
created: '2026-11-11'
description: HTML Pub is an AI‑powered publishing platform by Leadpages that lets users create landing pages, websites, portfolios, blogs, and e‑commerce sites instantly through natural‑language prompts. Built on the team’s 12‑year landing‑page expertise, the service hosts each page live at a unique URL and offers integrations, analytics, and a MCP server for AI model publishing. It targets marketers, creators, and developers seeking rapid, code‑free web publishing.
image: https://htmlpub.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.htmlpub.com requiring OAuth.
  name: HTML Pub MCP Server
  slug: htmlpub-com-mcp-yml
modified: '2026-11-11'
name: HTML Pub
nav: Providers
network: true
overview: 'HTML Pub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Publishing, Landing Pages, Websites, and Marketing.


  The HTML Pub catalog on APIs.io includes 1 Spectral governance ruleset.


  HTML Pub''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: HTML Pub Plans Pricing
  plan_count: 4
  slug: htmlpub-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: HTML Pub API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: htmlpub-com-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 30.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/htmlpub-com/htmlpub-com-2026-12-08T215227.png
security:
- kind: domain-security
  name: HTML Pub Domain Security
  slug: htmlpub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: htmlpub-com
tags:
- Artificial Intelligence
- Publishing
- Landing Pages
- Websites
- Marketing
website: https://htmlpub.com/
---
