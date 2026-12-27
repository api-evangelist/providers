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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for SuperProfile platform
  name: SuperProfile API
  slug: superprofile-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/superprofile-bio/plans/superprofile-bio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superprofile-bio-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/superprofile-bio/cli/superprofile-bio-cli.yml
  title: ''
  type: CLI
  url: cli/superprofile-bio-cli.yml
- group: agent
  href: https://artifacts.apis.io/superprofile-bio/llms/superprofile-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superprofile-bio-llms.txt
- group: agent
  href: https://artifacts.apis.io/superprofile-bio/mcp/superprofile-bio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superprofile-bio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/superprofile-bio/well-known/superprofile-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superprofile-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/superprofile-bio/hosts/superprofile-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superprofile-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/superprofile-bio/vendors/superprofile-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superprofile-bio-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://superprofile.bio/changelog
- group: auth
  href: https://artifacts.apis.io/superprofile-bio/security/superprofile-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superprofile-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superprofile.bio/
- group: docs
  title: ''
  type: Documentation
  url: https://superprofile.bio/docs
- group: docs
  title: ''
  type: APIReference
  url: https://superprofile.bio/mcp/docs
- group: company
  title: ''
  type: Blog
  url: https://superprofile.bio/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superprofile.bio/about/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superprofile.bio/about/privacy-policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://superprofile.bio/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.superprofile.bio/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI or other machine‑readable contract was found at the API host despite probing known spec endpoints.
  evidence:
  - status: dns_error
    url: https://api.superprofile.bio/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: SuperProfile provides an all‑in‑one toolkit for creators, coaches, freelancers and anyone looking to monetize digital content. It offers features such as Auto DMs, digital product sales, landing pages, email automation, and community memberships, enabling users to engage audiences, sell products, and manage payments without needing multiple separate tools. The platform emphasizes ease of use, quick setup, and integrated payment processing, aiming to simplify online business operations for creators.
image: https://framerusercontent.com/assets/7wl9f5KpcaPo3J1nDheObKJ2r1Q.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.superprofile.bio requiring OAuth.
  name: SuperProfile MCP Server
  slug: superprofile-bio-mcp-yml
modified: '2026-11-26'
name: SuperProfile
nav: Providers
network: true
overview: 'SuperProfile is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Creator Tools, Digital Products, Event Management, Automation, and Link-in-bio.


  SuperProfile''s developer surface includes CLI, changelog, documentation, API reference, engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: SuperProfile Plans Pricing
  plan_count: 3
  slug: superprofile-bio-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 23.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SuperProfile Domain Security
  slug: superprofile-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superprofile-bio
tags:
- Creator Tools
- Digital Products
- Event Management
- Automation
- Link-in-bio
- Coaching Platforms
website: https://superprofile.bio/
---
