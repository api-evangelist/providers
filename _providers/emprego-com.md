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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/emprego-com/plans/emprego-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emprego-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/emprego-com/llms/emprego-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emprego-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/emprego-com/mcp/emprego-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emprego-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/emprego-com/well-known/emprego-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emprego-com-security.txt
- group: agent
  href: https://artifacts.apis.io/emprego-com/well-known/emprego-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emprego-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/emprego-com/hosts/emprego-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emprego-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emprego-com/vendors/emprego-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emprego-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emprego.com/terms
- group: auth
  title: ''
  type: Security
  url: https://emprego.com/jobs/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emprego.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://emprego.com/jobs/category/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emprego
- group: auth
  href: https://artifacts.apis.io/emprego-com/security/emprego-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emprego-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emprego-com/security/emprego-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emprego-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emprego.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://emprego.com/pricing/employers
- group: operate
  title: ''
  type: Contact
  url: https://emprego.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://emprego.com/faq
- group: docs
  title: ''
  type: Documentation
  url: https://emprego.com/guides
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite accessible documentation.
  evidence:
  - status: 0
    url: https://api.emprego.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Emprego.com is a global job search platform that aggregates real-time job openings from companies worldwide, offering multilingual support and tools for candidates to create profiles, receive email alerts, and apply efficiently. Employers can post jobs, access hiring tools, and reach a diverse talent pool. The service emphasizes signal over noise, providing up-to-date listings, career guides, salary benchmarks, and a premium option for enhanced visibility. It operates across many countries and languages, aiming to connect anyone, anywhere with the right job as soon as it appears.
image: https://emprego.com/og/site-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at emprego.com.
  name: Emprego.com MCP Server
  slug: emprego-com-mcp-yml
modified: '2026-11-06'
name: Emprego.com
nav: Providers
network: true
overview: 'Emprego.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Recruiting, Global, Multilingual, and Career Guides.


  Emprego.com''s developer surface includes pricing, FAQ, documentation, and 16 more developer resources.'
plans:
- name: Emprego.com Plans Pricing
  plan_count: 3
  slug: emprego-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 20.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 70.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emprego.com Domain Security
  slug: emprego-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Emprego.com Vulnerability Disclosure
  slug: emprego-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: emprego-com
tags:
- Job Search
- Recruiting
- Global
- Multilingual
- Career Guides
website: https://emprego.com/
---
